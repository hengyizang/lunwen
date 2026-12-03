"""Incremental storage for held-out physical scenarios during E9."""
from pathlib import Path

from .common import read_frame, write_frame


class VerificationCheckpoints:
    def __init__(self, ctx, signature):
        self.ctx = ctx
        self.master = ctx.out / "verification/physical_option_scenarios.parquet"
        self.folder = self.master.parent / "physical_batches" / signature
        self.rows = []
        if self.master.exists():
            frame = read_frame(self.master)
            self.rows.extend(frame.loc[frame.physical_signature == signature].to_dict("records"))
        self.published = len(self.rows)
        for path in sorted(self.folder.glob("batch-*.parquet")):
            offset = int(path.stem.split("-")[1])
            if offset < self.published:
                continue
            if offset != len(self.rows):
                raise ValueError(f"E9 物理复算断点不连续：{path.name}")
            self.rows.extend(read_frame(path).to_dict("records"))
        self.saved = len(self.rows)

    def flush(self):
        import pandas as pd
        if self.saved < len(self.rows):
            path = self.folder / f"batch-{self.saved:09d}.parquet"
            write_frame(pd.DataFrame(self.rows[self.saved:]), path)
            self.saved = len(self.rows)

    def publish(self):
        import pandas as pd
        if self.published == len(self.rows):
            return
        write_frame(pd.DataFrame(self.rows), self.master)
        self.ctx.artifact(self.master)
        self.published = self.saved = len(self.rows)
        for path in self.folder.glob("batch-*.parquet"):
            path.unlink()
