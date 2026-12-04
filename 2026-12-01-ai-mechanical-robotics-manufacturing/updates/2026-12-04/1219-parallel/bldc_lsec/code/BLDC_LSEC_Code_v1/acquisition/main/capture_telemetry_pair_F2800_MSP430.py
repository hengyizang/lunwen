#!/usr/bin/env python3
"""
Launch the independent F280049C and MSP430 telemetry recorders as one
coordinated capture.

The child recorders open COM20 and COM3 before the scheduled start, discard
pre-start UART data, and write separate CSV files with a shared run ID.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from threading import Thread
from typing import Dict, List, Sequence, TextIO, Tuple

from telemetry_capture_schedule import UTC, format_utc, parse_start_at


SCRIPT_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPT_DIRECTORY.parents[1]
DEFAULT_OUTPUT_DIR = REPOSITORY_ROOT / "captures" / "Telemetry_Pairs"
F280_RECORDER = SCRIPT_DIRECTORY / "capture_f280049c_shadow_observer.py"
MSP_RECORDER = SCRIPT_DIRECTORY / "capture_motor_data_F280049C_encoder.py"
MINIMUM_ARM_SECONDS = 10.0


def resolve_start_at(args: argparse.Namespace) -> datetime:
    """Return a future UTC start from either an absolute time or a delay."""
    if args.start_at is not None:
        start_at = args.start_at
    else:
        start_at = datetime.now(UTC) + timedelta(seconds=args.start_delay)

    remaining = start_at.timestamp() - time.time()
    if remaining < MINIMUM_ARM_SECONDS:
        raise ValueError(
            f"The shared start {format_utc(start_at)} is only {remaining:.1f} "
            f"seconds away. Allow at least {MINIMUM_ARM_SECONDS:.0f} seconds "
            "to open both serial ports and arm Saleae."
        )

    return start_at


def default_run_id(start_at: datetime) -> str:
    """Build a reproducible paired-capture run ID from the planned UTC start."""
    return f"telemetry_pair_{start_at.strftime('%Y%m%dT%H%M%SZ')}"


def format_local(timestamp: datetime) -> str:
    """Format the planned start in the telemetry laptop's local timezone."""
    return timestamp.astimezone().isoformat(timespec="seconds")


def build_child_commands(
    args: argparse.Namespace, start_at: datetime, run_id: str
) -> Dict[str, List[str]]:
    """Build the two recorder commands without executing them."""
    start_at_text = format_utc(start_at)
    child_python = [sys.executable]
    if args.print_live:
        child_python.append("-u")
    common = [
        "--duration",
        str(args.duration),
        "--output-dir",
        str(args.output_dir),
        "--run-id",
        run_id,
        "--test-id",
        args.test_id,
        "--start-at",
        start_at_text,
    ]

    msp_command = [
        *child_python,
        str(MSP_RECORDER),
        "--port",
        args.msp_port,
        "--baud",
        str(args.msp_baud),
        "--motor-id",
        args.motor_id,
        "--platform",
        args.msp_platform,
        "--firmware-commit",
        args.msp_firmware_build,
        "--session-id",
        args.session_id or run_id,
        "--direction",
        args.direction,
        "--operating-mode",
        args.operating_mode,
        "--load-condition",
        args.load_condition,
        "--speed-ref-rpm",
        args.speed_ref_rpm,
        "--gui-duty-command-pct",
        args.gui_duty_command_pct,
        "--speed-stability-outcome",
        args.speed_stability_outcome,
        "--nominal-vdc",
        args.nominal_vdc,
        "--pwm-frequency-hz",
        args.pwm_frequency_hz,
        "--f280-max-age-ms",
        str(args.f280_max_age_ms),
        "--speed-reference-source",
        args.speed_reference_source,
        *common,
    ]
    if args.vdc_volts_per_count is not None:
        msp_command.extend(
            [
                "--vdc-volts-per-count",
                str(args.vdc_volts_per_count),
                "--vdc-offset-v",
                str(args.vdc_offset_v),
            ]
        )

    f280_command = [
        *child_python,
        str(F280_RECORDER),
        "--port",
        args.f280_port,
        "--baud",
        str(args.f280_baud),
        "--motor-id",
        args.motor_id,
        "--firmware-build",
        args.f280_firmware_build,
        *common,
    ]
    if args.ieee_bemf_zcd:
        f280_command.append("--ieee-bemf-zcd")
        msp_command.append("--ieee-bemf-zcd")
    if args.print_live:
        f280_command.append("--print-live")
        msp_command.append("--print-live")

    return {
        "F280": f280_command,
        "MSP430": msp_command,
    }


def terminate_processes(processes: Sequence[subprocess.Popen]) -> None:
    """Stop only child recorders launched by this process."""
    for process in processes:
        if process.poll() is None:
            process.terminate()

    for process in processes:
        try:
            process.wait(timeout=5.0)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def relay_child_output(label: str, stream: TextIO, log_file: TextIO) -> None:
    """Copy one child stream to its log and the parent console."""
    for line in stream:
        log_file.write(line)
        log_file.flush()
        print(f"[{label}] {line}", end="", flush=True)


def launch_recorders(
    commands: Dict[str, List[str]], output_dir: Path, run_id: str, print_live: bool
) -> Tuple[Dict[str, subprocess.Popen], List[TextIO], List[Thread]]:
    """Launch both recorder children and route each console stream to a log."""
    output_dir.mkdir(parents=True, exist_ok=True)
    processes: Dict[str, subprocess.Popen] = {}
    log_files: List[TextIO] = []
    output_threads: List[Thread] = []

    try:
        for label, command in commands.items():
            log_path = output_dir / f"{run_id}_{label.lower()}_capture.log"
            log_file = log_path.open("w", encoding="utf-8")
            log_files.append(log_file)
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE if print_live else log_file,
                stderr=subprocess.STDOUT,
                text=print_live,
                bufsize=1 if print_live else -1,
            )
            processes[label] = process
            if print_live:
                if process.stdout is None:
                    raise RuntimeError(f"{label} recorder has no output stream.")
                output_thread = Thread(
                    target=relay_child_output,
                    args=(label, process.stdout, log_file),
                    daemon=True,
                )
                output_thread.start()
                output_threads.append(output_thread)
            print(f"{label} recorder started (PID {process.pid}); log: {log_path}")
    except OSError:
        terminate_processes(list(processes.values()))
        for output_thread in output_threads:
            output_thread.join()
        for log_file in log_files:
            log_file.close()
        raise

    return processes, log_files, output_threads


def wait_for_recorders(processes: Dict[str, subprocess.Popen]) -> int:
    """Return success only if both recorder children exit successfully."""
    pending = dict(processes)
    failures: Dict[str, int] = {}

    try:
        while pending:
            for label, process in list(pending.items()):
                return_code = process.poll()
                if return_code is None:
                    continue

                del pending[label]
                if return_code == 0:
                    print(f"{label} recorder completed successfully.")
                    continue

                failures[label] = return_code
                print(
                    f"ERROR: {label} recorder exited with code {return_code}.",
                    file=sys.stderr,
                )
                terminate_processes(list(pending.values()))
                pending.clear()
                break

            if pending:
                time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopping both recorder children...", file=sys.stderr)
        terminate_processes(list(pending.values()))
        return 130

    return 0 if not failures else 1


def build_parser() -> argparse.ArgumentParser:
    """Create the reusable one-terminal paired-capture launcher CLI."""
    parser = argparse.ArgumentParser(
        description=(
            "Start coordinated F280049C and MSP430 telemetry capture from "
            "one terminal."
        )
    )
    parser.add_argument("--ieee-bemf-zcd", action="store_true", help="Write fixed BLDC-LSEC controller and encoder schemas, with a PI extension for speed runs.")
    parser.add_argument(
        "--duration",
        type=float,
        default=60.0,
        help="Recording duration in seconds after the shared start (default: 60).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for both CSV files and child logs.",
    )
    parser.add_argument(
        "--run-id",
        default="",
        help="Shared run ID; defaults to an ID derived from the start time.",
    )
    parser.add_argument(
        "--test-id",
        default="paired_telemetry",
        help="Shared test identifier written into both CSV files.",
    )
    parser.add_argument(
        "--motor-id",
        default="BL17E19-02-RO",
        help="Motor identifier written into both CSV files.",
    )
    parser.add_argument(
        "--session-id",
        default="",
        help="Persistent laboratory-session identifier; defaults to --run-id.",
    )
    parser.add_argument(
        "--direction",
        default="CW",
        help="Commanded motor direction recorded with the MSP430 capture.",
    )
    parser.add_argument(
        "--operating-mode",
        default="bemf_zcd",
        help="MSP430 operating-mode label.",
    )
    parser.add_argument(
        "--load-condition",
        default="no_load",
        help="Reproducible load label, e.g. no_load or measured_small_load.",
    )
    parser.add_argument(
        "--speed-ref-rpm",
        default="",
        help=(
            "Predeclared RPM target after a documented duty-to-speed pilot; "
            "metadata only and not a controller command."
        ),
    )
    parser.add_argument(
        "--gui-duty-command-pct",
        default="",
        help=(
            "Duty percentage already set through the GUI; capture metadata only "
            "and never a motor or GUI command."
        ),
    )
    parser.add_argument(
        "--speed-stability-outcome",
        default="unassessed",
        help="Run outcome label updated after quality control.",
    )
    parser.add_argument(
        "--nominal-vdc",
        default="",
        help="Nominal DC-bus voltage in volts.",
    )
    parser.add_argument(
        "--pwm-frequency-hz",
        default="15000",
        help="Configured MSP430 PWM frequency in hertz.",
    )
    parser.add_argument(
        "--vdc-volts-per-count",
        type=float,
        default=None,
        help="Validated Vdc calibration gain in volts per raw ADC count.",
    )
    parser.add_argument(
        "--vdc-offset-v",
        type=float,
        default=0.0,
        help="Validated Vdc calibration offset in volts.",
    )
    parser.add_argument(
        "--f280-max-age-ms",
        type=int,
        default=100,
        help="Maximum F280 encoder-relay age accepted as ground truth.",
    )
    parser.add_argument(
        "--speed-reference-source",
        default="F280049C_encoder_relay",
        help="Label stored with valid F280 encoder speed references.",
    )
    parser.add_argument(
        "--print-live",
        action="store_true",
        help="Tee prefixed decoded child telemetry and rejected F280 BEMF lines to the console.",
    )

    schedule = parser.add_mutually_exclusive_group()
    schedule.add_argument(
        "--start-at",
        type=parse_start_at,
        metavar="ISO-8601",
        help=(
            "Shared absolute start with UTC offset, for example "
            "2026-11-13T16:30:00-05:00."
        ),
    )
    schedule.add_argument(
        "--start-delay",
        type=float,
        default=45.0,
        help=(
            "Seconds from launcher start to the shared capture start "
            "(default: 45)."
        ),
    )

    f280 = parser.add_argument_group("F280 recorder")
    f280.add_argument(
        "--f280-port",
        default="COM20",
        help="F280 SCI-B port (default: COM20).",
    )
    f280.add_argument("--f280-baud", type=int, default=115200, help="F280 SCI-B baud rate.")
    f280.add_argument(
        "--f280-firmware-build",
        default="",
        help="Exact flashed F280 firmware commit or build identifier.",
    )

    msp = parser.add_argument_group("MSP430 recorder")
    msp.add_argument("--msp-port", default="COM3", help="MSP430 telemetry port.")
    msp.add_argument("--msp-baud", type=int, default=115200, help="MSP430 telemetry baud rate.")
    msp.add_argument(
        "--msp-platform",
        default="MSP430_BEMF_ZCD",
        help="MSP430 platform identifier written to its CSV.",
    )
    msp.add_argument(
        "--msp-firmware-build",
        default="",
        help="Exact flashed MSP430 firmware commit or build identifier.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.duration <= 0.0:
        print("ERROR: --duration must be greater than zero.", file=sys.stderr)
        return 2
    if args.start_delay <= 0.0:
        print("ERROR: --start-delay must be greater than zero.", file=sys.stderr)
        return 2
    if args.f280_baud <= 0 or args.msp_baud <= 0:
        print("ERROR: serial baud rates must be greater than zero.", file=sys.stderr)
        return 2

    try:
        start_at = resolve_start_at(args)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    run_id = args.run_id or default_run_id(start_at)
    record = None
    if args.ieee_bemf_zcd:
        from ieee_capture import start_manifest, finish_manifest
        try:
            record = start_manifest(args, start_at, run_id)
        except (ValueError, OSError) as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 2
    commands = build_child_commands(args, start_at, run_id)
    print(f"Shared run ID: {run_id}")
    print(f"Shared capture start (local): {format_local(start_at)}")
    print(f"Shared capture start (UTC): {format_utc(start_at)}")
    print(
        "Arm Saleae and the scope now. Both telemetry recorders will begin "
        "at the displayed shared start."
    )

    try:
        processes, log_files, output_threads = launch_recorders(
            commands, args.output_dir, run_id, args.print_live
        )
    except OSError as error:
        print(f"ERROR: Cannot start telemetry recorder: {error}", file=sys.stderr)
        if record is not None:
            finish_manifest(args.output_dir, record, 2)
        return 2

    try:
        result = wait_for_recorders(processes)
        if record is not None:
            finish_manifest(args.output_dir, record, result)
        return result
    finally:
        for output_thread in output_threads:
            output_thread.join()
        for log_file in log_files:
            log_file.close()


if __name__ == "__main__":
    raise SystemExit(main())
