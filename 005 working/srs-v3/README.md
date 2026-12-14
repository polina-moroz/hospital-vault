# SRS v3.1 build

Google Doc: https://docs.google.com/document/d/1dAT9i8s5YOmXfNCphIcuPbk4SFXOG994enDUdFBti7Q/edit (same Doc as v3.0, content replaced; earlier versions in the Doc history).

- Section 3 follows the MVP feature list ([features.csv](features.csv), copy of the Google Sheet "Hospital.com MVP feature list"): one subsection per feature, same numbers, phase per feature (Phase 1 = MVP, Phase 2, To decide = TBD).
- Rules come from hospital_ba live/pages; [build31.py](build31.py) maps each requirement section (and some single rules) to a feature. A new section prefix in hospital_ba needs a line in its SEC map, or the build stops.
- Acceptance criteria, user stories and status/WBS tags are not carried. Open questions without an "Until answered" default go to section 9; questions with a default and "To confirm with the client" blocks are not carried.
- Sections 1-2: [intro31.md](intro31.md); sections 4-8: [tail31.md](tail31.md); change log: [appendix31.md](appendix31.md).
- Output is HTML with compact styles (Arial 10/9 pt, 1.15 line spacing, fixed column widths), uploaded in place of the Doc content. Header and footer are not kept by the upload.

Rebuild: `bash .claude/hooks/kit-python.sh "<this folder>/build31.py" <hospital_ba>/live/pages ~/.workspace-mcp/attachments/srs31.html`, then replace the Doc content with that file (google-workspace update_drive_file, source_format html).

v3.0 files (build.py, decisions.py, oq.txt, intro.md, tail.md, fmtops.py) are kept for history.
