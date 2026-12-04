"""BLDC-LSEC v1 acquisition tables. The paired launcher owns the run manifest."""
import csv
import hashlib
import json
import math
import re
import sys
import time
from contextlib import ExitStack
from pathlib import Path

import serial
from telemetry_capture_schedule import format_utc, utc_now, wait_for_start

PI_FIELDS = ['control_mode','target_rpm','filtered_rpm','speed_error','pi_p','pi_i','pi_duty','pi_sat','speed_valid','speed_age_ms']
MSP_KEYS = ['run_id','sample_index','capture_start_utc','timestamp_us']
MSP_ENGINEERING = ['pwm_duty_cmd_pct','vdc_est_V','encoder_reference_valid','dropped_sample_counter']
F280_FIELDS = ['run_id','sample_index','capture_start_utc','host_elapsed_s','fw_time_s','ms','encoder_rpm',
               'encoder_count_unwrapped','encoder_raw_position','raw']

def writer(stack,path,fields):
    stream=stack.enter_context(path.open('x',newline='',encoding='utf-8'))
    csv_writer=csv.DictWriter(stream,fields)
    csv_writer.writeheader()
    return csv_writer

def start_manifest(args,start_at,run_id):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+',run_id):raise ValueError('Use a filename-safe run ID.')
    pi=args.operating_mode=='bemf_zcd_speed_pi'
    if args.operating_mode not in ('bemf_zcd','bemf_zcd_speed_pi') or args.msp_platform!='MSP430_BEMF_ZCD':
        raise ValueError('IEEE capture needs MSP430_BEMF_ZCD and bemf_zcd or bemf_zcd_speed_pi.')
    if bool(args.gui_duty_command_pct)==pi or bool(args.speed_ref_rpm)!=pi:
        raise ValueError('Supply only the applicable command: GUI duty for duty runs or target RPM for speed PI.')
    value=float(args.speed_ref_rpm if pi else args.gui_duty_command_pct)
    if not math.isfinite(value) or value<0 or (not pi and value>100) or (pi and value==0):
        raise ValueError('Invalid command value.')
    if not all((args.msp_firmware_build,args.f280_firmware_build,args.load_condition,args.nominal_vdc,args.pwm_frequency_hz)):
        raise ValueError('Record both flashed build identifiers, load condition, nominal bus voltage and PWM frequency.')
    if not all(math.isfinite(float(v)) and float(v)>0 for v in (args.nominal_vdc,args.pwm_frequency_hz,args.duration)):
        raise ValueError('Supply finite, positive nominal voltage, PWM frequency and capture duration.')
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise ValueError('Choose a fresh or empty run directory.')
    args.output_dir.mkdir(parents=True,exist_ok=True)
    mode='speed_rpm' if pi else 'gui_duty_pct'
    record=dict(schema='BLDC-LSEC/1',status='armed',run_id=run_id,session_id=args.session_id or run_id,
        test_id=args.test_id,motor_id=args.motor_id,platform=args.msp_platform,operating_mode=args.operating_mode,
        direction=args.direction,load_condition=args.load_condition,command_kind=mode,command_value=value,
        nominal_vdc_V=float(args.nominal_vdc),pwm_frequency_Hz=float(args.pwm_frequency_hz),
        msp_firmware_build=args.msp_firmware_build,f280_firmware_build=args.f280_firmware_build,
        scheduled_start_utc=format_utc(start_at),duration_s=args.duration,f280_max_age_ms=args.f280_max_age_ms,
        speed_reference_source=args.speed_reference_source,msp_port=args.msp_port,f280_port=args.f280_port,
        msp_baud=args.msp_baud,f280_baud=args.f280_baud,python=sys.version.split()[0],pyserial=serial.__version__)
    if args.vdc_volts_per_count is not None:
        record['vdc_calibration']={'volts_per_count':args.vdc_volts_per_count,'offset_V':args.vdc_offset_v}
    folder=Path(__file__).parent
    record['recorder_sha256']={name:hashlib.sha256((folder/name).read_bytes()).hexdigest() for name in
        ('ieee_capture.py','telemetry_capture_schedule.py','capture_telemetry_pair_F2800_MSP430.py',
         'capture_motor_data_F280049C_encoder.py','capture_f280049c_shadow_observer.py')}
    with (args.output_dir/'run.json').open('x',encoding='utf-8') as f:json.dump(record,f,indent=2)
    return record

def finish_manifest(folder,record,status):
    record['status']='recorded' if status==0 else 'incomplete'
    record['exit_code']=status
    tmp=folder/'run.json.part'
    tmp.write_text(json.dumps(record,indent=2),encoding='utf-8')
    tmp.replace(folder/'run.json')

def capture_msp(args,base_fields,derive,gap_counter):
    pi=args.operating_mode=='bemf_zcd_speed_pi'
    expected=[*base_fields,*(PI_FIELDS if pi else [])]
    folder=Path(args.output_dir)
    previous=None; dropped=0; accepted=0; rejected=0
    with ExitStack() as stack:
        port=stack.enter_context(serial.Serial(args.port,args.baud,timeout=.15))
        data=writer(stack,folder/'msp.csv',MSP_KEYS+list(base_fields)+MSP_ENGINEERING+['raw'])
        extension=writer(stack,folder/'pi.csv',['run_id','sample_index']+PI_FIELDS) if pi else None
        # Consume pre-start traffic so a long countdown cannot fill the USB/UART buffers.
        def discard_prestart_bytes():
            available = port.in_waiting
            if available:
                port.read(available)

        wait_for_start(args.start_at, while_armed=discard_prestart_bytes)
        port.reset_input_buffer()
        start=utc_now();t0=time.monotonic_ns(); deadline=t0+round(args.duration*1e9)
        buffer=b''
        while time.monotonic_ns()<deadline:
            piece=port.readline()
            now=time.monotonic_ns()
            if now>deadline:break
            buffer+=piece
            if not buffer.endswith(b'\n'):
                if len(buffer)>4096:
                    raise ValueError('MSP UART exceeded the expected line length without a terminator.')
                continue
            line=buffer.rstrip(b'\r\n').decode('ascii',errors='backslashreplace')
            buffer=b''
            if not line.startswith('BEMFZ,'):continue
            values=line.split(',')[1:]
            if len(values)!=len(expected):
                if len(values) in (len(base_fields),len(base_fields)+len(PI_FIELDS)) and all(re.fullmatch(r'-?\d+',v) for v in values):
                    raise ValueError('MSP frame layout differs from the selected control mode; verify the flashed build.')
                rejected+=1;print(f'[RAW REJECTED] {line}',flush=True);continue
            if not all(re.fullmatch(r'-?\d+',v) for v in values):
                rejected+=1;print(f'[RAW REJECTED] {line}',flush=True);continue
            payload=dict(zip(expected,values))
            previous,dropped=gap_counter(payload['tseq'],previous,dropped)
            derived=derive(payload,args,dropped)
            row=dict(run_id=args.run_id,sample_index=accepted,capture_start_utc=start,
                     timestamp_us=(now-t0)//1000,raw=line,encoder_reference_valid=int('speed_gt_rpm' in derived and int(payload['f280age'])>=0),
                     dropped_sample_counter=dropped,vdc_est_V=derived['vdc_est_V'],pwm_duty_cmd_pct=derived.get('pwm_duty_cmd_pct',''))
            row.update((key,payload[key]) for key in base_fields)
            data.writerow(row)
            if extension is not None:
                extension.writerow({'run_id':args.run_id,'sample_index':accepted,**{key:payload[key] for key in PI_FIELDS}})
            accepted+=1
            if args.print_live:print(f"[MSP] n={accepted} state={payload['state']} duty={payload['duty']} rpm={payload['rpm']} encoder={payload['f280rpm']}",flush=True)
    print(f'MSP accepted={accepted}, rejected={rejected}, detected sequence gaps={dropped}',flush=True)
    if not accepted:raise ValueError('No valid MSP BEMFZ samples in the scheduled interval.')
