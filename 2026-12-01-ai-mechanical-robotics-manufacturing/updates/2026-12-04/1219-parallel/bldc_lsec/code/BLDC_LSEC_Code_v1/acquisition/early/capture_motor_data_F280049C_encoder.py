#!/usr/bin/env python3
"""
Capture F280049C encoder BLDC data simultaneously from:
1) UART telemetry (LaunchPad / firmware)
2) Oscilloscope via VISA/SCPI (optional)

Outputs a single timestamped CSV file with merged rows.

Examples:
    python scripts/capture_motor_data_F280049C_encoder.py --port COM12 --baud 115200 --duration 30
    python scripts/capture_motor_data_F280049C_encoder.py --telemetry-port COM12 --telemetry-baud 115200 --gui-port COM5 --duration 30
    python scripts/capture_motor_data_F280049C_encoder.py --port COM12 --baud 115200 --duration 30 \
      --scope ASRL6::INSTR --channels CHAN1 CHAN2 CHAN3 CHAN4
    python scripts/capture_motor_data_F280049C_encoder.py --port COM3 --baud 115200 --duration 30 --output-dir "C:/git/BLDCMotorsControl/captures" --motor-id BL17 --platform MSP430_F280_HYBRID --test-id sensorless_startup_encoder_truth --direction CW --operating-mode bemf_zcd --nominal-vdc 17 --pwm-frequency-hz 15000 --firmware-commit <EXACT_FLASHED_COMMIT> --print-live --include-diag
"""

from __future__ import annotations

import argparse
import csv
import queue
import threading
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import serial
from serial import SerialException

from telemetry_capture_schedule import (
    format_utc,
    parse_start_at,
    utc_now,
    wait_for_start,
)

try:
    import pyvisa
except Exception:
    pyvisa = None


# Sensorless-specific telemetry fields
DEFAULT_FIELDS = [
    "tseq",      # MSP430 compact BEMF-ZCD supervisory sequence
    "ms",
    "state",
    "fault",
    "commst",    # commutation state (1-6) - SENSORLESS ONLY
    "duty",
    "target",
    "pwmper",    # PWM period in 25 MHz timer ticks
    "spd",       # Raw BEMF period-count feedback, not RPM
    "rpm",       # Native MSP430 BEMF/open-loop RPM estimate
    "msp430_bemf_rpm",  # MSP430 BEMF-derived mechanical speed estimate
    "encoder_rpm",
    "elhz",      # electrical Hz - SENSORLESS ONLY
    "bemf",      # BEMF integration threshold - SENSORLESS ONLY
    "bemfraw",   # Raw 12-bit floating-phase ADC sample
    "bemfsamp",  # BEMF detector sample after firmware scaling
    "bemfmid",   # Detector midpoint after firmware scaling
    "bemfsum",   # BEMF integration accumulator
    "bemfblank", # PWM cycles elapsed since commutation
    "bemfcomm",  # BEMF threshold commutation-event counter
    "bemfvalid", # Closed-loop BEMF state flag
    "vccmV",     # DC-bus estimate in millivolts
    "vcc",       # Raw DC-bus ADC counts
    "iph",       # Phase-A CSA protection/diagnostic proxy; not a phase-current measurement
    "shuntraw",  # Raw single-shunt ADC count before firmware offset handling
    "run",
    "dir",       # Firmware direction bit
    "syncen",    # MSP430 P7.4/TB0.2 synchronization-output enable
    "syncpw",    # P7.4/TB0.2 high pulse width in 25 MHz timer ticks
    # Hall sensor validation fields (BL17 branch)
    "hall",      # Raw Hall state (1-6, 0/7=fault)
    "hsec",      # Hall-derived expected sector (1-6)
    "hmatch",    # BEMF vs Hall match (1=match, 0=mismatch)
    "hvalid",    # Hall sensor valid (1=valid, 0=fault)
    "htrans",    # Hall transition count
    "hinv",      # Hall invalid-state count
    "hrpm",      # Hall-derived RPM (independent ground truth)
    # MSP430-native SMO+PLL shadow observer fields
    "smost",     # observer state: acquiring, tracking, locked, or rejected
    "smolock",   # observer lock flag; does not authorize commutation handoff
    "smofrm",    # coherent PWM-timed ADC-frame sequence
    "smoacc",    # accepted observer-frame count
    "smorej",    # rejected observer-frame count
    "smorsn",    # latest observer rejection reason
    "smoang",    # electrical angle in unsigned Q16 turns
    "smospd",    # electrical speed in millihertz
    "smorpm",    # observer mechanical RPM estimate
    "smoerr",    # PLL phase error in signed Q16 turns
    "smomag",    # equivalent-control BEMF-vector magnitude
    "smova",    # reserved; zero in the compact current-model ADC frame
    "smovb",    # reserved; zero in the compact current-model ADC frame
    "smocand",   # candidate observer commutation state
    "smomode",   # 1 only while SMO owns commutation
    "smohs",     # 0=BEMF, 1=ready, 2=SMO active, 3=BEMF fallback
    "smoq",      # sustained handoff-quality score in observer frames
    "smooe",     # consecutive BEMF offset-calibration events
    "smooff",    # learned SMO electrical-angle-to-sector offset, Q16 turns
    "smofb",     # safety fallback count for the current motor run
    "smoslp",    # variable sigmoid slope, Q12
    "smosvf",    # filtered electrical-speed magnitude used by the sigmoid
    "smores",    # alpha/beta current-estimation residual in ADC counts
    "smoprof",   # 0=recovery, 1=ADC validation, 2=SMO-drive validation
    "smopwm",    # PWM period in 25 MHz timer ticks used by the observer
    "smorate",   # realized observer update rate in hertz
    "smopre",    # PWM periods per observer frame
    "smoisrl",   # latest BEMF ISR duration in PWM-timer ticks
    "smoisrm",   # maximum BEMF ISR duration in PWM-timer ticks
    "smoobsl",   # latest foreground observer duration in PWM-timer ticks
    "smoobsm",   # maximum foreground observer duration in PWM-timer ticks
    # F280049C encoder-speed relay telemetry from the MSP430
    "f280ok",    # 1 after at least one CRC-valid F280 frame has been received
    "f280seq",   # F280 frame sequence number; use to measure received cadence/gaps
    "f280age",   # MSP430 milliseconds since the latest CRC-valid F280 frame; stale-data guard
    "f280pos",   # Signed unwrapped F280 encoder count; retained for IEEE-DATA ground truth
    "f280rpm",   # Signed F280 encoder mechanical RPM; primary BL17 speed reference when f280stat bit 0 is set
    "f280stat",  # Bit 0=encoder valid; other protocol bits are retained but not emitted separately
    # F280049C firmware rows (positional CSV, see sci_comms.c)
    "fw_time_s",
    "encoder_count_unwrapped",
    "hall_state", "hall_rpm",
    "hall_sector",
	"control_mode", "target_rpm", "ramped_rpm", "speed_error",
    "pi_p", "pi_i", "pi_duty", "pi_sat", "fault_code",
    "ialph", "ibeta", "iestA", "iestB", "imeasA", "imeasB",
    "r00_fault", "r01_vgs", "r02_ctrl", "r03_hs", "r04_ls", "r05_ocp", "r06_csa",
    "bemfA", "bemfB", "bemfC", "cs", "spi_to", "en", "lastfault",
    "qpos", "qalign", "qdelta", "qpp", "qsign", "qsector", "comm", "qtotal",
    "packet_type",
    "bemf_a_raw", "bemf_b_raw", "bemf_c_raw", "adcc_soc0_eoc", "bemf_float_raw",
    "bemf_sum", "bemf_threshold", "blank_count", "bemf_midpoint_raw", "comm_state",
    "lastfault", "state", "bemf_run_min", "bemf_run_max", "handoff_state",
    "handoff_delay_ticks", "run_ticks", "run_commutations",
    "handoff_armed", "handoff_sector_count", "handoff_zc_ticks",
    "handoff_sector_ticks", "handoff_pre_cross_samples",
    "handoff_post_cross_samples", "handoff_timing_rejects",
    "handoff_last_cross_ticks",
]

# Column order emitted by SCI_SendTelemetry() / SCI_SendDiagnosticNow().
TELEMETRY_COLUMNS = [
    "fw_time_s", "ms", "duty", "refrpm", "encoder_rpm", "hall_rpm",
    "ialph", "ibeta", "iestA", "iestB", "imeasA", "imeasB",
    "encoder_count_unwrapped", "hall_state", "hall_sector",
	"control_mode", "target_rpm", "ramped_rpm", "speed_error",
    "pi_p", "pi_i", "pi_duty", "pi_sat", "fault_code",
]

DIAG_COLUMNS = [
    "state", "fault",
    "r00_fault", "r01_vgs", "r02_ctrl", "r03_hs", "r04_ls", "r05_ocp", "r06_csa",
    "vcc", "bemfA", "bemfB", "bemfC", "cs", "spi_to", "en", "lastfault",
    # encoder tail, present only when ENABLE_ENCODER_COMMUTATION = 1
    "qpos", "qalign", "qdelta", "qpp", "qsign", "qsector", "comm", "encoder_rpm", "qtotal",
]

BEMF_TELEMETRY_COLUMNS = [
    "fw_time_s", "ms", "duty", "refrpm", "encoder_rpm",
    "bemf_a_raw", "bemf_b_raw", "bemf_c_raw", "adcc_soc0_eoc", "bemf_float_raw",
    "bemf_sum", "bemf_threshold", "blank_count", "bemf_midpoint_raw",
    "encoder_count_unwrapped", "comm_state", "control_mode", "target_rpm",
    "ramped_rpm", "speed_error", "pi_p", "pi_i", "pi_duty", "pi_sat",
    "fault_code", "lastfault", "state", "bemf_run_min", "bemf_run_max",
    "handoff_state", "handoff_delay_ticks", "run_ticks", "run_commutations",
    "handoff_armed", "handoff_sector_count",
    "handoff_zc_ticks", "handoff_sector_ticks", "handoff_pre_cross_samples",
    "handoff_post_cross_samples", "handoff_timing_rejects",
    "handoff_last_cross_ticks",
]

BEMF_TELEMETRY_COLUMNS_PRE_HANDOFF_COUNTERS = BEMF_TELEMETRY_COLUMNS[:-4]

MSP430_BEMF_ZCD_COLUMNS = [
    "tseq",
    "ms",
    "state",
    "fault",
    "commst",
    "duty",
    "target",
    "pwmper",
    "spd",
    "rpm",
    "elhz",
    "vcc",
    "vccmV",
    "iph",
    "shuntraw",
    "dir",
    "hall",
    "hvalid",
    "htrans",
    "hinv",
    "hrpm",
    "bemfraw",
    "bemfsamp",
    "bemfmid",
    "bemfsum",
    "bemf",
    "bemfblank",
    "bemfcomm",
    "bemfvalid",
    "run",
    "syncen",
    "syncpw",
    "smoprof",
    "f280ok",
    "f280seq",
    "f280age",
    "f280pos",
    "f280rpm",
    "f280stat",
]


def try_parse_kv_line(line: str) -> Dict[str, str]:
    """
    Parse flexible telemetry formats:
      key=value,key=value
      key:value,key:value
      CSV with header is handled by raw logging only.
    """
    out: Dict[str, str] = {}

    normalized = line.replace(";", ",")
    parts = [p.strip() for p in normalized.split(",") if p.strip()]

    for p in parts:
        if "=" in p:
            k, v = p.split("=", 1)
            out[k.strip()] = v.strip()
        elif ":" in p:
            k, v = p.split(":", 1)
            out[k.strip()] = v.strip()

    if "rpm" in out and "msp430_bemf_rpm" not in out:
        out["msp430_bemf_rpm"] = out["rpm"]

    return out


def parse_firmware_line(line: str) -> Dict[str, str]:
    """Parse the F280049C telemetry and diagnostic CSV packets."""
    if line.startswith("#"):
        return {}

    if line.startswith("BEMFZ,"):
        values = line.split(",")[1:]
        if len(values) != len(MSP430_BEMF_ZCD_COLUMNS):
            return {}

        payload = dict(zip(MSP430_BEMF_ZCD_COLUMNS, values))
        payload["msp430_bemf_rpm"] = payload["rpm"]
        return {"packet_type": "msp430_bemf_zcd", **payload}

    if line.startswith("DIAG,"):
        values = line.split(",")[1:]
        return {
            "packet_type": "diag",
            **dict(zip(DIAG_COLUMNS, values)),
        }

    if line.startswith("BEMF,"):
        values = line.split(",")[1:]
        if len(values) == len(BEMF_TELEMETRY_COLUMNS):
            return {
                "packet_type": "bemf_telemetry",
                **dict(zip(BEMF_TELEMETRY_COLUMNS, values)),
            }
        if len(values) == len(BEMF_TELEMETRY_COLUMNS_PRE_HANDOFF_COUNTERS):
            return {
                "packet_type": "bemf_telemetry",
                **dict(zip(BEMF_TELEMETRY_COLUMNS_PRE_HANDOFF_COUNTERS, values)),
            }

    values = [value.strip() for value in line.split(",")]
    if len(values) == len(TELEMETRY_COLUMNS):
        return {
            "packet_type": "telemetry",
            **dict(zip(TELEMETRY_COLUMNS, values)),
        }

    if "=" in line:
        parsed = try_parse_kv_line(line)
        if "ms" in parsed:
            return {"packet_type": "telemetry_kv", **parsed}

    return {}


def format_live_uart(payload: Dict[str, str]) -> str:
    """Return a readable summary of a decoded firmware UART packet."""
    if payload.get("packet_type") == "msp430_bemf_zcd":
        return (
            "seq={tseq} duty={duty}/{pwmper} rpm={rpm} "
            "f280rpm={f280rpm} state={state} fault={fault} "
            "bemf={bemfsum}/{bemf} sync={syncen}:{syncpw}"
        ).format(**payload)
    if payload.get("packet_type") == "telemetry":
        return (
            "time={fw_time_s}s duty={duty} "
            "encoder_rpm={encoder_rpm} hall_rpm={hall_rpm} "
            "hall_state={hall_state} hall_sector={hall_sector} "
            "mode={control_mode} target_rpm={target_rpm} "
            "ramped_rpm={ramped_rpm} pi_duty={pi_duty} pi_sat={pi_sat} "
            "fault_code={fault_code}"
        ).format(**payload)
    if payload.get("packet_type") == "bemf_telemetry":
        return (
            "time={fw_time_s}s duty={duty} encoder_rpm={encoder_rpm} "
            "comm_state={comm_state} bemf_float={bemf_float_raw} "
            "bemf_sum={bemf_sum}/{bemf_threshold} bemf_midpoint={bemf_midpoint_raw} "
            "bemf_run={bemf_run_min}..{bemf_run_max} "
            "fault_code={fault_code} lastfault={lastfault} state={state}"
        ).format(**payload)

    return payload.get("raw", "")


def parse_integer(value: str) -> Optional[int]:
    """Return an integer telemetry value or None when the field is absent."""
    try:
        return int(value, 0)
    except (TypeError, ValueError):
        return None


def update_dropped_sample_counter(
    sequence_text: str,
    previous_sequence: Optional[int],
    dropped_samples: int,
) -> Tuple[Optional[int], int]:
    """Track gaps in the 16-bit MSP430 compact-telemetry sequence."""
    sequence = parse_integer(sequence_text)
    if sequence is None or sequence < 0 or sequence > 0xFFFF:
        return previous_sequence, dropped_samples

    if previous_sequence is None:
        return sequence, dropped_samples

    delta = (sequence - previous_sequence) & 0xFFFF
    if delta == 0:
        return previous_sequence, dropped_samples
    if delta < 0x8000:
        return sequence, dropped_samples + delta - 1

    # A large backward jump is a target reset or out-of-order host delivery.
    return sequence, dropped_samples


def derive_capture_fields(
    payload: Dict[str, str],
    args: argparse.Namespace,
    dropped_samples: int,
) -> Dict[str, str]:
    """Build engineering and quality fields without fabricating calibration data."""
    values = {"dropped_sample_counter": str(dropped_samples)}
    duty_counts = parse_integer(payload.get("duty", ""))
    pwm_period = parse_integer(payload.get("pwmper", ""))
    vcc_counts = parse_integer(payload.get("vcc", ""))
    vcc_millivolts = parse_integer(payload.get("vccmV", ""))
    f280_ok = parse_integer(payload.get("f280ok", ""))
    f280_status = parse_integer(payload.get("f280stat", ""))
    f280_age = parse_integer(payload.get("f280age", ""))
    f280_rpm = payload.get("f280rpm", "")
    f280_position = payload.get("f280pos", "")

    if duty_counts is not None and pwm_period is not None and pwm_period > 0:
        values["pwm_duty_cmd_pct"] = f"{(100.0 * duty_counts) / pwm_period:.4f}"

    if vcc_millivolts is not None:
        values["vdc_est_V"] = f"{vcc_millivolts / 1000.0:.4f}"

    if vcc_counts is not None and args.vdc_volts_per_count is not None:
        values["vdc_V"] = (
            f"{(vcc_counts * args.vdc_volts_per_count) + args.vdc_offset_v:.6f}"
        )

    f280_speed_valid = (
        f280_ok == 1
        and f280_status is not None
        and (f280_status & 0x01) != 0
        and f280_age is not None
        and f280_age <= args.f280_max_age_ms
        and f280_rpm != ""
    )
    if f280_speed_valid:
        values["speed_reference_source"] = args.speed_reference_source
        values["speed_measured_rpm"] = f280_rpm
        values["speed_gt_rpm"] = f280_rpm
        if f280_position != "":
            values["encoder_count_unwrapped"] = f280_position

    return values


def list_visa_resources() -> List[str]:
    if pyvisa is None:
        return []

    rm = pyvisa.ResourceManager()
    return list(rm.list_resources())


class UartReader(threading.Thread):
    def __init__(
        self,
        port: str,
        baud: int,
        out_q: queue.Queue,
        stop_event: threading.Event,
        debug: bool = False,
        include_diag: bool = False,
    ):
        super().__init__(daemon=True)
        self.port = port
        self.baud = baud
        self.out_q = out_q
        self.stop_event = stop_event
        self.debug = debug
        self.include_diag = include_diag

    def run(self) -> None:
        try:
            with serial.Serial(self.port, self.baud, timeout=0.2) as ser:
                self.out_q.put(("status", time.time(), {"message": f"UART opened: {self.port} @ {self.baud} baud"}))
                buffer = ""
                lines_received = 0
                lines_matched = 0

                while not self.stop_event.is_set():
                    # Read available data
                    if ser.in_waiting > 0:
                        chunk = ser.read(ser.in_waiting)
                        buffer += chunk.decode(errors="ignore")
                    else:
                        # Small delay if no data available
                        time.sleep(0.01)
                        continue

                    # Process complete lines (ending with \n)
                    while "\n" in buffer:
                        line, buffer = buffer.split("\n", 1)
                        line = line.strip()

                        # Skip empty lines
                        if not line:
                            continue

                        lines_received += 1

                        # Only process lines that start with expected telemetry format
                        parsed = parse_firmware_line(line)
                        if parsed:
                            if parsed.get("packet_type") == "diag" and not self.include_diag:
                                continue
                            lines_matched += 1
                            host_ts = time.time()
                            self.out_q.put(("uart", host_ts, {"raw": line, **parsed}))
                        elif self.debug:
                            # In debug mode, show all non-matching lines
                            self.out_q.put(("status", time.time(), {"message": f"[UART RAW] {line}"}))

                self.out_q.put(("status", time.time(), {"message": f"UART closed. Lines: {lines_received}, Matched: {lines_matched}"}))

        except SerialException as ex:
            self.out_q.put(
                (
                    "status",
                    time.time(),
                    {
                        "message": (
                            f"UART open failed on {self.port} @ {self.baud}: {ex}. "
                            "Close any app currently using this COM port and retry."
                        )
                    },
                )
            )


def probe_port_open(port: str, baud: int) -> str:
    """
    Returns a short status string for a port without holding it open.
    """
    try:
        with serial.Serial(port, baud, timeout=0.2):
            return f"Port {port} is available (not currently held by another app)."
    except SerialException:
        return f"Port {port} is currently in use (likely opened by GUI)."


class ScopeReader(threading.Thread):
    def __init__(
        self,
        resource: str,
        channels: List[str],
        out_q: queue.Queue,
        stop_event: threading.Event,
        sample_period: float,
    ):
        super().__init__(daemon=True)
        self.resource = resource
        self.channels = channels
        self.out_q = out_q
        self.stop_event = stop_event
        self.sample_period = sample_period

    def run(self) -> None:
        if pyvisa is None:
            self.out_q.put(("status", time.time(), {"message": "pyvisa not installed; scope logging disabled"}))
            return

        rm = pyvisa.ResourceManager()
        inst = rm.open_resource(self.resource)
        inst.timeout = 2000

        # Safe defaults for many SCPI devices.
        try:
            inst.write_termination = "\n"
            inst.read_termination = "\n"
        except Exception:
            pass

        while not self.stop_event.is_set():
            t0 = time.time()
            sample: Dict[str, str] = {}

            for ch in self.channels:
                try:
                    # Generic command used by Rigol-like scopes.
                    # Adjust if your model differs.
                    val = inst.query(f":MEASure:ITEM? VAVG,{ch}").strip()
                    sample[ch] = val
                except Exception as ex:
                    sample[ch] = f"ERR:{ex}"

            self.out_q.put(("scope", t0, sample))

            dt = time.time() - t0
            sleep_left = self.sample_period - dt
            if sleep_left > 0:
                time.sleep(sleep_left)


def run_capture(args: argparse.Namespace) -> Path:
    stop_event = threading.Event()
    q: queue.Queue = queue.Queue()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"sensorless_capture_{time.strftime('%Y%m%d_%H%M%S')}.csv"

    telemetry_port = args.telemetry_port if args.telemetry_port else args.port
    telemetry_baud = args.telemetry_baud if args.telemetry_baud else args.baud

    threads: List[threading.Thread] = []

    if args.gui_port:
        q.put(("status", time.time(), {"message": probe_port_open(args.gui_port, args.gui_baud)}))

    if not args.no_uart:
        uart_reader = UartReader(
            telemetry_port,
            telemetry_baud,
            q,
            stop_event,
            debug=args.print_live,
            include_diag=args.include_diag,
        )
        threads.append(uart_reader)
    else:
        q.put(("status", time.time(), {"message": "UART capture disabled (--no-uart)."}))

    if args.scope:
        threads.append(ScopeReader(args.scope, args.channels, q, stop_event, args.scope_sample_period))

    for t in threads:
        t.start()

    fields = list(dict.fromkeys(DEFAULT_FIELDS + args.extra_fields))
    scope_fields = list(args.channels) if args.scope else []

    header = [
        "run_id",
        "session_id",
        "motor_id",
        "platform",
        "test_id",
        "direction_cmd",
        "operating_mode",
        "load_condition",
        "speed_ref_rpm",
        "gui_duty_command_pct",
        "speed_stability_outcome",
        "nominal_vdc_V",
        "pwm_frequency_Hz",
        "firmware_commit",
        "scheduled_start_utc",
        "capture_start_utc",
        "sample_index",
        "timestamp_us",
        "host_ts",
        "time_s",
        "src",
        "raw",
        "pwm_duty_cmd_pct",
        "vdc_est_V",
        "vdc_V",
        "speed_reference_source",
        "speed_measured_rpm",
        "speed_gt_rpm",
        "encoder_count_raw",
        "dropped_sample_counter",
        *fields,
        *scope_fields,
    ]

    try:
        wait_for_start(args.start_at)
    except ValueError:
        stop_event.set()
        for thread in threads:
            thread.join(timeout=1.0)
        raise

    scheduled_start_utc = (
        format_utc(args.start_at) if args.start_at is not None else ""
    )
    capture_start_utc = utc_now()
    start_time = time.time()
    end_time = start_time + args.duration

    rows_written = 0
    sample_index = 0
    last_telemetry_sequence: Optional[int] = None
    dropped_samples = 0

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()

        while time.time() < end_time:
            try:
                src, host_ts, payload = q.get(timeout=0.2)
            except queue.Empty:
                continue

            if host_ts < start_time:
                continue

            row: Dict[str, str] = {k: "" for k in header}
            row["run_id"] = args.run_id
            row["session_id"] = args.session_id
            row["motor_id"] = args.motor_id
            row["platform"] = args.platform
            row["test_id"] = args.test_id
            row["direction_cmd"] = args.direction
            row["operating_mode"] = args.operating_mode
            row["load_condition"] = args.load_condition
            row["speed_ref_rpm"] = args.speed_ref_rpm
            row["gui_duty_command_pct"] = args.gui_duty_command_pct
            row["speed_stability_outcome"] = args.speed_stability_outcome
            row["nominal_vdc_V"] = args.nominal_vdc
            row["pwm_frequency_Hz"] = args.pwm_frequency_hz
            row["firmware_commit"] = args.firmware_commit
            row["scheduled_start_utc"] = scheduled_start_utc
            row["capture_start_utc"] = capture_start_utc
            row["sample_index"] = str(sample_index)
            row["timestamp_us"] = str(int((host_ts - start_time) * 1000000.0))
            row["host_ts"] = f"{host_ts:.6f}"
            row["time_s"] = f"{host_ts - start_time:.3f}"
            row["src"] = src
            row["dropped_sample_counter"] = str(dropped_samples)

            if src == "uart":
                row["raw"] = payload.get("raw", "")
                for k in fields:
                    if k in payload:
                        row[k] = payload[k]
                if payload.get("packet_type") == "msp430_bemf_zcd":
                    last_telemetry_sequence, dropped_samples = (
                        update_dropped_sample_counter(
                            payload.get("tseq", ""),
                            last_telemetry_sequence,
                            dropped_samples,
                        )
                    )
                row.update(derive_capture_fields(payload, args, dropped_samples))
                if args.print_live:
                    print(f"[UART] {format_live_uart(payload)}")
            elif src == "scope":
                for ch in scope_fields:
                    if ch in payload:
                        row[ch] = payload[ch]
            else:
                row["raw"] = payload.get("message", "")
                if args.print_live:
                    print(f"[STATUS] {row['raw']}")

            writer.writerow(row)
            rows_written += 1
            sample_index += 1

    stop_event.set()
    for t in threads:
        t.join(timeout=1.0)

    if rows_written == 0:
        print(
            "No samples captured. Ensure UART telemetry is enabled and/or provide a valid --scope resource."
        )

    return out_path


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Capture Sensorless BLDC UART + scope data into CSV")
    p.add_argument("--ieee-bemf-zcd", action="store_true", help="Write the BLDC-LSEC acquisition tables through the paired launcher.")

    p.add_argument("--port", default="COM12", help="Serial port for firmware telemetry (default: COM12)")
    p.add_argument("--baud", type=int, default=115200, help="Serial baud rate (default: 115200)")
    p.add_argument("--telemetry-port", default="", help="Telemetry UART port (recommended: COM12)")
    p.add_argument("--telemetry-baud", type=int, default=0, help="Telemetry UART baud rate")
    p.add_argument("--gui-port", default="", help="Optional GUI-owned port to probe only (recommended: COM5)")
    p.add_argument("--gui-baud", type=int, default=115200, help="GUI port baud for probing (default: 115200)")
    p.add_argument("--no-uart", action="store_true", help="Disable UART capture and log scope only")
    p.add_argument("--duration", type=float, default=30.0, help="Capture time in seconds")
    p.add_argument("--output-dir", default="captures", help="Directory for CSV output")
    p.add_argument("--run-id", default="", help="Stable run identifier stored in every output row")
    p.add_argument("--motor-id", default="UNSPECIFIED", help="Motor/configuration identifier, e.g. BL17")
    p.add_argument("--platform", default="F280049C", help="Controller platform identifier")
    p.add_argument("--test-id", default="", help="Test-matrix row identifier")
    p.add_argument(
        "--session-id",
        default="",
        help="Persistent laboratory-session identifier; defaults to --run-id",
    )
    p.add_argument("--direction", default="", help="Commanded direction, e.g. CW or CCW")
    p.add_argument("--operating-mode", default="", help="Operating mode label")
    p.add_argument(
        "--load-condition",
        default="unspecified",
        help="Load label, for example no_load or measured_small_load",
    )
    p.add_argument(
        "--speed-ref-rpm",
        default="",
        help=(
            "Predeclared experimental RPM target after a documented duty-to-speed "
            "pilot; metadata only and never sent to the motor controller"
        ),
    )
    p.add_argument(
        "--gui-duty-command-pct",
        default="",
        help=(
            "Duty percentage already set through the GUI; capture metadata only, "
            "never a motor or GUI command, and independent of the "
            "firmware-observed pwm_duty_cmd_pct"
        ),
    )
    p.add_argument(
        "--speed-stability-outcome",
        default="unassessed",
        help="Run outcome label; update after quality control, e.g. stable or marginal",
    )
    p.add_argument("--nominal-vdc", default="", help="Nominal DC-bus voltage in volts")
    p.add_argument("--pwm-frequency-hz", default="", help="Configured PWM frequency in hertz")
    p.add_argument("--firmware-commit", default="", help="Firmware Git commit or build identifier")
    p.add_argument(
        "--vdc-volts-per-count",
        type=float,
        default=None,
        help="Validated Vdc calibration gain in volts per raw vcc count",
    )
    p.add_argument(
        "--vdc-offset-v",
        type=float,
        default=0.0,
        help="Validated Vdc calibration offset in volts",
    )
    p.add_argument(
        "--f280-max-age-ms",
        type=int,
        default=100,
        help="Maximum F280 encoder-relay age accepted as ground truth (default: 100)",
    )
    p.add_argument(
        "--speed-reference-source",
        default="F280049C_encoder_relay",
        help="Label for the independently relayed encoder speed reference",
    )
    p.add_argument(
        "--start-at",
        type=parse_start_at,
        default=None,
        metavar="ISO-8601",
        help=(
            "Absolute recording start with timezone, e.g. "
            "2026-11-13T15:45:00-05:00. Pre-start reader data is discarded."
        ),
    )

    p.add_argument("--scope", default="", help="VISA scope resource, e.g. USB0::... or ASRL6::INSTR")
    p.add_argument(
        "--channels",
        nargs="+",
        default=["CHAN1", "CHAN2", "CHAN3", "CHAN4"],
        help="Scope channels to query",
    )
    p.add_argument(
        "--scope-sample-period",
        type=float,
        default=0.02,
        help="Scope sample period in seconds (default: 0.02 = 50 Hz)",
    )

    p.add_argument(
        "--extra-fields",
        nargs="*",
        default=[],
        help="Additional UART telemetry keys to keep as columns",
    )
    p.add_argument(
        "--list-visa",
        action="store_true",
        help="List VISA resources and exit",
    )
    p.add_argument(
        "--print-live",
        action="store_true",
        help="Print incoming UART/status lines to console while logging",
    )
    p.add_argument(
        "--include-diag",
        action="store_true",
        help="Include periodic DIAG packets in the output CSV and live display",
    )

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.run_id:
        args.run_id = f"BLDCLSEC_{args.motor_id}_{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}"
    if not args.session_id:
        args.session_id = args.run_id
    if args.f280_max_age_ms < 0:
        parser.error("--f280-max-age-ms must be zero or greater")

    if args.list_visa:
        resources = list_visa_resources()
        if not resources:
            print("No VISA resources found (or pyvisa unavailable).")
        else:
            print("VISA resources:")
            for r in resources:
                print(f"  {r}")
        return 0

    try:
        if args.ieee_bemf_zcd:
            from ieee_capture import capture_msp
            capture_msp(args, MSP430_BEMF_ZCD_COLUMNS, derive_capture_fields, update_dropped_sample_counter)
            return 0
        path = run_capture(args)
    except (ValueError, OSError) as error:
        print(f"ERROR: {error}")
        return 2
    print(f"Sensorless capture complete: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
