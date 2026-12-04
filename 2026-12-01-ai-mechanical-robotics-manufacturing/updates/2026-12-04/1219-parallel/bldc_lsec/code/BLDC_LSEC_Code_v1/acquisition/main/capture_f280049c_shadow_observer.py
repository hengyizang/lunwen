#!/usr/bin/env python3
"""
Capture F280049C Stage 1 shadow-observer telemetry from its dedicated SCI-B
USB-UART port. This does not open or depend on the MSP430 telemetry port.

Default hardware connection:
    COM20 at 115200 baud through a 3.3-V USB-UART adapter:
      F280 J1.4 / GPIO40 / SCI-B TX -> adapter RX
      F280 J1.3 / GPIO13 / SCI-B RX -> adapter TX (optional for this recorder)
      common ground

    The MSP430 remains on COM3 and is not opened by this script.

Example:
    python capture_f280049c_shadow_observer.py --duration 60 --print-live
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence

import serial
from serial import SerialException

from telemetry_capture_schedule import (
    format_utc,
    parse_start_at,
    utc_now,
    wait_for_start,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_DIR = REPOSITORY_ROOT / "captures" / "F280049C_Shadow_Observer"
STARTUP_CADENCE_PRIMING_ROWS = 3

# Must match the BEMF header emitted by F280 sci_comms.c.
BEMF_COLUMNS = [
    "fw_time_s",
    "ms",
    "duty_counts",
    "target_duty_counts",
    "encoder_rpm",
    "bemf_a_raw",
    "bemf_b_raw",
    "bemf_c_raw",
    "current_sense_ready",
    "phase_current_a_raw",
    "phase_current_b_raw",
    "phase_current_c_raw",
    "bemf_float_raw",
    "bemf_sum",
    "bemf_threshold",
    "blank_count",
    "bemf_midpoint_raw",
    "encoder_count_unwrapped",
    "comm_state",
    "control_mode",
    "target_rpm",
    "ramped_rpm",
    "speed_error_rpm",
    "pi_p",
    "pi_i",
    "pi_duty_counts",
    "pi_saturated",
    "fault_code",
    "last_fault_code",
    "state",
    "bemf_run_min",
    "bemf_run_max",
    "handoff_state",
    "handoff_delay_ticks",
    "run_ticks",
    "run_commutations",
    "handoff_armed",
    "handoff_sector_count",
    "handoff_zc_ticks",
    "handoff_sector_ticks",
    "handoff_pre_cross_samples",
    "handoff_post_cross_samples",
    "handoff_timing_rejects",
    "handoff_last_cross_ticks",
    "current_a_provisional_ma",
    "current_b_provisional_ma",
    "current_c_provisional_ma",
    "smo_i_alpha_ma",
    "smo_i_beta_ma",
    "smo_e_alpha_mv",
    "smo_e_beta_mv",
    "smo_electrical_angle_q16",
    "smo_electrical_speed_millihz",
    "smo_mechanical_rpm",
    "smo_pll_valid",
    "smo_pll_samples",
    "current_frame_sequence",
    "current_adc_overflows",
    "bemf_adc_overflows",
    "encoder_raw_position",
    "encoder_speed_update_sequence",
    "sync_state",
    "sync_period_ticks",
    "sync_period_us_nominal",
    "sync_age_us_nominal",
    "sync_reject_count",
    "sync_capture_edge_sequence",
    "sync_inputxbar5_seen",
    "sync_inputxbar4_seen",
    "sync_inputxbar7_seen",
    "sync_inputxbar6_seen",
    "sync_inputxbar7_edge_sequence",
    "sync_inputxbar6_edge_sequence",
    "sync_ecap_event1_flag",
    "sync_ecap_capture1_ticks",
    "sync_ecap2_event1_flag",
    "sync_ecap2_capture1_ticks",
    "sync_ecap2_ecctl0_raw",
    "sync_ecap2_ecctl1_raw",
    "sync_ecap2_ecctl2_raw",
    "sync_ecap_ecctl0_raw",
    "sync_ecap_ecctl1_raw",
    "sync_ecap_ecctl2_raw",
    "sync_ecap_eceint_raw",
    "sync_inputxbar4_select_raw",
    "sync_inputxbar5_select_raw",
    "sync_inputxbar6_select_raw",
    "sync_inputxbar7_select_raw",
    "hall_state_at_sync",
    "hall_state_at_eoc",
    "commutation_state",
    "floating_phase",
    "expected_bemf_slope",
    "sample_delay_ticks",
    "sector_blank_remaining",
    "float_raw_counts",
    "vsen_vm_counts",
    "float_bemf_mv",
    "sample_accepted",
    "sample_reject_reason",
    "sample_reject_count",
]

SYNC_DIAGNOSTIC_COLUMNS = [
    "sync_capture_edge_sequence",
    "sync_inputxbar5_seen",
    "sync_ecap_event1_flag",
    "sync_ecap_capture1_ticks",
]

ECAP_INPUT_XBAR4_DIAGNOSTIC_COLUMNS = [
    "sync_inputxbar4_seen",
]

ECAP_INPUT_XBAR7_DIAGNOSTIC_COLUMNS = [
    "sync_inputxbar7_seen",
    "sync_inputxbar7_select_raw",
]

ECAP_INPUT_XBAR7_EDGE_DIAGNOSTIC_COLUMNS = [
    "sync_inputxbar7_edge_sequence",
]

ECAP2_DIAGNOSTIC_COLUMNS = [
    "sync_ecap2_event1_flag",
    "sync_ecap2_capture1_ticks",
    "sync_ecap2_ecctl0_raw",
    "sync_ecap2_ecctl1_raw",
    "sync_ecap2_ecctl2_raw",
]

ECAP2_LOOPBACK_DIAGNOSTIC_COLUMNS = [
    "sync_inputxbar6_seen",
    "sync_inputxbar6_edge_sequence",
    "sync_inputxbar6_select_raw",
]

ECAP_CONFIGURATION_DIAGNOSTIC_COLUMNS = [
    "sync_ecap_ecctl0_raw",
    "sync_ecap_ecctl1_raw",
    "sync_ecap_ecctl2_raw",
    "sync_ecap_eceint_raw",
    "sync_inputxbar4_select_raw",
    "sync_inputxbar5_select_raw",
]

PREVIOUS_ECAP2_LOOPBACK_BEMF_COLUMNS = [
    column
    for column in BEMF_COLUMNS
    if column not in ECAP2_LOOPBACK_DIAGNOSTIC_COLUMNS
]

PREVIOUS_ECAP2_DIAGNOSTIC_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_ECAP2_LOOPBACK_BEMF_COLUMNS
    if column not in ECAP2_DIAGNOSTIC_COLUMNS
]

PREVIOUS_INPUT_XBAR7_EDGE_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_ECAP2_DIAGNOSTIC_BEMF_COLUMNS
    if column not in ECAP_INPUT_XBAR7_EDGE_DIAGNOSTIC_COLUMNS
]

PREVIOUS_INPUT_XBAR7_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_INPUT_XBAR7_EDGE_BEMF_COLUMNS
    if column not in ECAP_INPUT_XBAR7_DIAGNOSTIC_COLUMNS
]

PREVIOUS_ECAP_CONFIGURATION_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_INPUT_XBAR7_BEMF_COLUMNS
    if column not in ECAP_CONFIGURATION_DIAGNOSTIC_COLUMNS
]

PREVIOUS_DIAGNOSTIC_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_ECAP_CONFIGURATION_BEMF_COLUMNS
    if column not in ECAP_INPUT_XBAR4_DIAGNOSTIC_COLUMNS
]

LEGACY_BEMF_COLUMNS = [
    column
    for column in PREVIOUS_DIAGNOSTIC_BEMF_COLUMNS
    if column not in SYNC_DIAGNOSTIC_COLUMNS
]

BACK_EMF_ZCD_BEMF_COLUMNS = [
    "fw_time_s",
    "ms",
    "duty_counts",
    "target_duty_counts",
    "encoder_rpm",
    "bemf_a_raw",
    "bemf_b_raw",
    "bemf_c_raw",
    "adcc_soc0_eoc",
    "bemf_float_raw",
    "bemf_sum",
    "bemf_threshold",
    "blank_count",
    "bemf_midpoint_raw",
    "encoder_count_unwrapped",
    "encoder_raw_position",
    "comm_state",
    "control_mode",
    "target_rpm",
    "ramped_rpm",
    "speed_error_rpm",
    "pi_p",
    "pi_i",
    "pi_duty_counts",
    "pi_saturated",
    "fault_code",
    "last_fault_code",
    "state",
    "bemf_run_min",
    "bemf_run_max",
    "handoff_state",
    "handoff_delay_ticks",
    "run_ticks",
    "run_commutations",
    "handoff_armed",
    "handoff_sector_count",
    "handoff_zc_ticks",
    "handoff_sector_ticks",
    "handoff_pre_cross_samples",
    "handoff_post_cross_samples",
    "handoff_timing_rejects",
    "handoff_last_cross_ticks",
]

BACK_EMF_ZCD_BEMF_COLUMNS_PRE_RAW_POSITION = [
    column
    for column in BACK_EMF_ZCD_BEMF_COLUMNS
    if column != "encoder_raw_position"
]

METADATA_COLUMNS = [
    "run_id",
    "motor_id",
    "test_id",
    "firmware_build",
    "scheduled_start_utc",
    "capture_start_utc",
    "host_utc",
    "host_elapsed_s",
    "raw",
    "adcc_soc0_eoc",
]


def parse_bemf_line(line: str) -> Optional[Dict[str, str]]:
    """Return decoded current, Back-EMF, loopback, or legacy telemetry."""
    if line.startswith("ENC1,"):
        fields = line.split(",")
        if len(fields) != 5:
            return None
        try:
            ms, rpm, position, raw_position = map(int, fields[1:])
        except ValueError:
            return None
        if not (0 <= ms <= 0xffffffff and -32768 <= rpm <= 32767
                and -0x80000000 <= position <= 0x7fffffff and 0 <= raw_position < 4000):
            return None
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(ms=str(ms), fw_time_s=f"{ms / 1000:.3f}", encoder_rpm=str(rpm),
                   encoder_count_unwrapped=str(position), encoder_raw_position=str(raw_position))
        return row
    if not line.startswith("BEMF,"):
        return None

    values = line.split(",")[1:]
    if len(values) == len(BACK_EMF_ZCD_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(BACK_EMF_ZCD_BEMF_COLUMNS, values))
        return row
    if len(values) == len(BACK_EMF_ZCD_BEMF_COLUMNS_PRE_RAW_POSITION):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(BACK_EMF_ZCD_BEMF_COLUMNS_PRE_RAW_POSITION, values))
        return row
    if len(values) == len(BEMF_COLUMNS):
        return dict(zip(BEMF_COLUMNS, values))
    if len(values) == len(PREVIOUS_ECAP2_LOOPBACK_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_ECAP2_LOOPBACK_BEMF_COLUMNS, values))
        return row
    if len(values) == len(PREVIOUS_ECAP2_DIAGNOSTIC_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_ECAP2_DIAGNOSTIC_BEMF_COLUMNS, values))
        return row
    if len(values) == len(PREVIOUS_INPUT_XBAR7_EDGE_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_INPUT_XBAR7_EDGE_BEMF_COLUMNS, values))
        return row
    if len(values) == len(PREVIOUS_INPUT_XBAR7_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_INPUT_XBAR7_BEMF_COLUMNS, values))
        return row
    if len(values) == len(PREVIOUS_ECAP_CONFIGURATION_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_ECAP_CONFIGURATION_BEMF_COLUMNS, values))
        return row
    if len(values) == len(PREVIOUS_DIAGNOSTIC_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(PREVIOUS_DIAGNOSTIC_BEMF_COLUMNS, values))
        return row
    if len(values) == len(LEGACY_BEMF_COLUMNS):
        row = dict.fromkeys(BEMF_COLUMNS, "")
        row.update(zip(LEGACY_BEMF_COLUMNS, values))
        return row

    return None


def output_path(output_dir: Path, run_id: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / f"f280_shadow_observer_{run_id}.csv"


def is_expected_cadence(
    interval_s: float, expected_rate_hz: float, tolerance: float
) -> bool:
    """Return whether a positive interval matches the configured rate."""
    expected_interval_s = 1.0 / expected_rate_hz
    allowed_error_s = expected_interval_s * tolerance
    return interval_s > 0.0 and abs(interval_s - expected_interval_s) <= allowed_error_s


def has_stable_startup_cadence(
    rows: Sequence[Dict[str, str]], expected_rate_hz: float, tolerance: float
) -> bool:
    """Require consecutive firmware and host intervals before writing a row."""
    if len(rows) != STARTUP_CADENCE_PRIMING_ROWS:
        return False

    for previous_row, row in zip(rows, rows[1:]):
        firmware_interval_s = float(row["fw_time_s"]) - float(
            previous_row["fw_time_s"]
        )
        host_interval_s = float(row["host_elapsed_s"]) - float(
            previous_row["host_elapsed_s"]
        )
        if not (
            is_expected_cadence(
                firmware_interval_s, expected_rate_hz, tolerance
            )
            and is_expected_cadence(host_interval_s, expected_rate_hz, tolerance)
        ):
            return False
    return True


def print_sample(row: Dict[str, str], samples: int) -> None:
    if row.get("raw", "").startswith("ENC1,"):
        print(f"samples={samples} t={row['fw_time_s']}s enc={row['encoder_rpm']} RPM "
              f"position={row['encoder_count_unwrapped']} raw_position={row['encoder_raw_position']}", flush=True)
        return
    print(
        "\r"
        f"samples={samples} t={row['fw_time_s']}s "
        f"enc={row['encoder_rpm']} RPM state={row['state']} "
        f"Iraw[A,B,C]=[{row['phase_current_a_raw']},"
        f"{row['phase_current_b_raw']},{row['phase_current_c_raw']}] "
        f"frame={row['current_frame_sequence']} "
        f"covf={row['current_adc_overflows']} "
        f"qpos={row['encoder_raw_position']} "
        f"eseq={row['encoder_speed_update_sequence']} "
        f"sync={row['sync_state']} "
        f"T={row['sync_period_ticks']}ticks "
        f"age={row['sync_age_us_nominal']}us "
        f"xbar=5:{row['sync_inputxbar5_seen']}/"
        f"4:{row['sync_inputxbar4_seen']}/"
        f"7:{row['sync_inputxbar7_seen']}/"
        f"6:{row['sync_inputxbar6_seen']} "
        f"xedge7={row['sync_inputxbar7_edge_sequence']} "
        f"xedge6={row['sync_inputxbar6_edge_sequence']} "
        f"cap={row['sync_ecap_capture1_ticks']}/"
        f"{row['sync_ecap_event1_flag']} "
        f"edges={row['sync_capture_edge_sequence']} "
        f"ecap={row['sync_ecap_ecctl0_raw']}/"
        f"{row['sync_ecap_ecctl1_raw']}/"
        f"{row['sync_ecap_ecctl2_raw']}/"
        f"{row['sync_ecap_eceint_raw']} "
        f"ecap2={row['sync_ecap2_capture1_ticks']}/"
        f"{row['sync_ecap2_event1_flag']} "
        f"ctl={row['sync_ecap2_ecctl0_raw']}/"
        f"{row['sync_ecap2_ecctl1_raw']}/"
        f"{row['sync_ecap2_ecctl2_raw']} "
        f"xsel=4:{row['sync_inputxbar4_select_raw']}/"
        f"5:{row['sync_inputxbar5_select_raw']}/"
        f"6:{row['sync_inputxbar6_select_raw']}/"
        f"7:{row['sync_inputxbar7_select_raw']} "
        f"phase={row['floating_phase']} "
        f"sample={row['sample_accepted']}/{row['sample_reject_reason']} "
        f"ready={row['current_sense_ready']} fault={row['fault_code']}   ",
        end="",
        flush=True,
    )


def capture(args: argparse.Namespace) -> int:
    run_id = args.run_id or time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    path = output_path(Path(args.output_dir), run_id)
    if args.ieee_bemf_zcd:
        from ieee_capture import F280_FIELDS
        path = Path(args.output_dir) / "f280.csv"
    valid_samples = 0
    invalid_bemf_packets = 0
    header_lines = 0
    startup_discarded_packets = 0
    previous_firmware_time: Optional[float] = None
    previous_host_elapsed: Optional[float] = None
    firmware_intervals = []
    host_intervals = []
    scheduled_start_utc = (
        format_utc(args.start_at) if args.start_at is not None else ""
    )

    print(f"Opening F280 SCI-B telemetry: {args.port} @ {args.baud} baud")
    if not args.ieee_bemf_zcd:
        print("Expected current routing: ISENA -> ADCINC0, ISENB -> ADCINB2, ISENC -> ADCINB1")

    try:
        with serial.Serial(args.port, args.baud, timeout=0.25) as port:
            try:
                wait_for_start(args.start_at)
            except ValueError as error:
                print(f"ERROR: {error}", file=sys.stderr)
                return 2

            port.reset_input_buffer()
            capture_start_utc = utc_now()
            start = time.monotonic()
            deadline = start + args.duration
            print(f"Recording {args.duration:.1f} s to: {path}")
            with path.open("x" if args.ieee_bemf_zcd else "w", newline="", encoding="utf-8") as file:
                fields = F280_FIELDS if args.ieee_bemf_zcd else METADATA_COLUMNS + BEMF_COLUMNS
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                startup_pending_rows: List[Dict[str, str]] = []
                capture_primed = False

                def write_sample(row: Dict[str, str]) -> None:
                    nonlocal previous_firmware_time
                    nonlocal previous_host_elapsed
                    nonlocal valid_samples

                    if args.ieee_bemf_zcd:
                        row["sample_index"] = str(valid_samples)
                        writer.writerow({name: row[name] for name in fields})
                    else:
                        writer.writerow(row)
                    file.flush()
                    valid_samples += 1

                    firmware_time = float(row["fw_time_s"])
                    host_elapsed = float(row["host_elapsed_s"])
                    if previous_firmware_time is not None:
                        firmware_intervals.append(
                            firmware_time - previous_firmware_time
                        )
                    if previous_host_elapsed is not None:
                        host_intervals.append(host_elapsed - previous_host_elapsed)
                    previous_firmware_time = firmware_time
                    previous_host_elapsed = host_elapsed

                    if args.print_live:
                        print_sample(row, valid_samples)

                while time.monotonic() < deadline:
                    line = port.readline().decode("utf-8", errors="replace").strip()
                    if not line:
                        continue
                    if line.startswith("#"):
                        header_lines += 1
                        continue

                    parsed = parse_bemf_line(line)
                    if args.ieee_bemf_zcd and parsed is not None and not line.startswith("ENC1,"):
                        if len(line.split(",")) != 1 + len(BACK_EMF_ZCD_BEMF_COLUMNS):
                            print("ERROR: unexpected F280 packet layout for this campaign.", file=sys.stderr)
                            return 2
                        try:
                            if not math.isfinite(float(parsed["fw_time_s"])):
                                raise ValueError()
                            for name in BACK_EMF_ZCD_BEMF_COLUMNS[1:]:
                                int(parsed[name])
                        except ValueError:
                            invalid_bemf_packets += 1
                            print(f"[RAW REJECTED] {line!a}", flush=True)
                            continue
                    if parsed is None:
                        if line.startswith(("BEMF,", "ENC1,")):
                            invalid_bemf_packets += 1
                            if args.print_live:
                                print(f"[RAW REJECTED] {line!a}", flush=True)
                        continue

                    now = time.monotonic()
                    row = {
                        "run_id": run_id,
                        "motor_id": args.motor_id,
                        "test_id": args.test_id,
                        "firmware_build": args.firmware_build,
                        "scheduled_start_utc": scheduled_start_utc,
                        "capture_start_utc": capture_start_utc,
                        "host_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                        "host_elapsed_s": f"{now - start:.3f}",
                        "raw": line,
                        **parsed,
                    }
                    if not capture_primed:
                        startup_pending_rows.append(row)
                        if len(startup_pending_rows) < STARTUP_CADENCE_PRIMING_ROWS:
                            continue

                        if has_stable_startup_cadence(
                            startup_pending_rows,
                            args.expected_rate_hz,
                            args.cadence_tolerance,
                        ):
                            for pending_row in startup_pending_rows:
                                write_sample(pending_row)
                            startup_pending_rows.clear()
                            capture_primed = True
                            continue

                        startup_pending_rows.pop(0)
                        startup_discarded_packets += 1
                        continue

                    write_sample(row)
    except SerialException as error:
        print(f"ERROR: Cannot open {args.port} at {args.baud} baud: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"ERROR: Cannot write {path}: {error}", file=sys.stderr)
        return 2

    if args.print_live and valid_samples:
        print()
    print(
        f"Capture complete: {valid_samples} valid F280 BEMF packets, "
        f"{invalid_bemf_packets} schema-mismatched BEMF packets, "
        f"{header_lines} header lines."
    )
    if startup_discarded_packets:
        print(
            "Discarded "
            f"{startup_discarded_packets} startup packet(s) that did not form "
            "a stable firmware-and-host cadence sequence."
        )

    if firmware_intervals and host_intervals:
        expected_interval = 1.0 / args.expected_rate_hz
        firmware_mean = sum(firmware_intervals) / len(firmware_intervals)
        host_mean = sum(host_intervals) / len(host_intervals)
        print(
            f"Cadence: firmware mean={firmware_mean:.3f} s, "
            f"host mean={host_mean:.3f} s, expected={expected_interval:.3f} s."
        )
        tolerance = expected_interval * args.cadence_tolerance
        if abs(host_mean - expected_interval) > tolerance:
            print(
                "WARNING: Host receive cadence is outside the configured tolerance. "
                f"Check the {args.port} adapter, baud rate, and F280 SCI-B firmware.",
                file=sys.stderr,
            )

    if valid_samples == 0:
        print(
            "ERROR: No cadence-primed F280 packets were recorded. Confirm the F280 "
            f"is flashed with the current firmware, SCI-B is wired to {args.port}, "
            "and telemetry is enabled.",
            file=sys.stderr,
        )
        return 1

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Capture standalone F280049C Stage 1 shadow-observer telemetry."
    )
    parser.add_argument("--ieee-bemf-zcd", action="store_true", help="Write the BLDC-LSEC encoder table.")
    parser.add_argument("--port", default="COM20", help="F280 SCI-B USB-UART port (default: COM20)")
    parser.add_argument("--baud", type=int, default=115200, help="SCI-B baud rate (default: 115200)")
    parser.add_argument("--duration", type=float, default=60.0, help="Capture duration in seconds (default: 60)")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR), help="CSV output directory")
    parser.add_argument("--run-id", default="", help="Run identifier; defaults to a UTC timestamp")
    parser.add_argument("--motor-id", default="BL17E19-02-RO", help="Motor identifier stored in the CSV")
    parser.add_argument("--test-id", default="stage1_shadow_observer", help="Test identifier stored in the CSV")
    parser.add_argument("--firmware-build", default="", help="Flashed firmware commit or build identifier")
    parser.add_argument(
        "--start-at",
        type=parse_start_at,
        default=None,
        metavar="ISO-8601",
        help=(
            "Absolute recording start with timezone, e.g. "
            "2026-11-13T15:45:00-05:00. The port opens first and pre-start "
            "telemetry is discarded."
        ),
    )
    parser.add_argument(
        "--expected-rate-hz",
        type=float,
        default=5.0,
        help="Expected F280 ASCII telemetry rate in hertz (default: 5)",
    )
    parser.add_argument(
        "--cadence-tolerance",
        type=float,
        default=0.25,
        help="Allowed relative host-cadence error before warning (default: 0.25)",
    )
    parser.add_argument("--print-live", action="store_true", help="Show each decoded F280 sample")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.duration <= 0:
        print("ERROR: --duration must be greater than zero.", file=sys.stderr)
        return 2
    if args.expected_rate_hz <= 0:
        print("ERROR: --expected-rate-hz must be greater than zero.", file=sys.stderr)
        return 2
    if args.cadence_tolerance < 0:
        print("ERROR: --cadence-tolerance cannot be negative.", file=sys.stderr)
        return 2
    return capture(args)


if __name__ == "__main__":
    raise SystemExit(main())
