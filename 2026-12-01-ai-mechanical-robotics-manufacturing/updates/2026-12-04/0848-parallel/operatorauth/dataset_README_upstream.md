# Teleoperated Stretch 3 operator dataset

Robot-side telemetry recorded while human operators teleoperated a Hello Robot Stretch 3 with a
gamepad. Eight operators repeated the same eight tasks on five separate days: 320 recordings,
2,898,881 frames and 16.4 hours of teleoperation. A recording is one task by one operator on one day.

```
dataset/
  README.md                                this file
  behavioural_authentication_dataset.sql   the pseudonymised PostgreSQL dump, plain SQL
  manifest.pdf                             schema, counts, protocol and channels, computed from the dump
```

## Use it

The evaluation playbooks (`playbooks.zip`, a separate record) read the dump directly: unpack both
archives into one folder so that `playbooks/` and `dataset/` sit side by side, then follow
`playbooks/README.md`. No database server is needed for that.

To query the data in PostgreSQL instead, restore it with psql 17.6 or newer (the dump opens with a
`\restrict` line that older clients reject):

```bash
createdb stretch_dataset
psql -d stretch_dataset -f behavioural_authentication_dataset.sql
```

The telemetry is in `data_frames`, one row per frame; `recordings`, `sessions`, `tasks` and `users`
describe who did what and when. `manifest.pdf` lists every table and channel.

## Privacy

Operators appear only as P-codes. The dump holds no names, no video, audio or images, and no host
or path that identifies a person or a site. Each operator's timestamps are shifted by a private
whole number of days: intervals within one operator are kept, calendar dates are not.

## AI disclosure

Anthropic Claude Opus 5.5 (Claude Code, Ultracode) was used to check the files in this folder for
correctness, formatting and linting. The model was allowed to make minor edits during these checks,
and the author checked and approved every edit.
