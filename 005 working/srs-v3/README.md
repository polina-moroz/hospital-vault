# SRS v3.1 build

Google Doc: https://docs.google.com/document/d/1dAT9i8s5YOmXfNCphIcuPbk4SFXOG994enDUdFBti7Q/edit (same Doc as v3.0, content replaced; earlier versions in the Doc history).

- Section 3 follows the MVP feature list ([features.csv](features.csv), copy of the Google Sheet "Hospital.com MVP feature list"): one subsection per feature, same numbers, phase per feature (Phase 1 = MVP, Phase 2, To decide = TBD).
- Rules come from hospital_ba live/pages; [build31.py](build31.py) maps each requirement section (and some single rules) to a feature. A new section prefix in hospital_ba needs a line in its SEC map, or the build stops.
- Acceptance criteria, user stories and status/WBS tags are not carried. Open questions without an "Until answered" default go to section 9; questions with a default and "To confirm with the client" blocks are not carried.
- Sections 1-2: [intro31.md](intro31.md); sections 4-8: [tail31.md](tail31.md); change log: [appendix31.md](appendix31.md).
- Output: HTML with compact styles, converted to DOCX by LibreOffice, then [docx_headers.py](docx_headers.py) adds the header (title, Confidential) and the footer (Page N of M), and [docx_fix.py](docx_fix.py) sets Arial, full-width tables with fixed columns, borders, header shading, repeated header rows and unsplit rows. The DOCX replaces the Doc content, so header, footer and page numbers survive the upload.

Rebuild: `bash .claude/hooks/kit-python.sh "<this folder>/build31.py" <hospital_ba>/live/pages ~/.workspace-mcp/attachments/srs31.html`, then `soffice --headless --convert-to "docx:MS Word 2007 XML" --infilter="HTML (StarWriter)" srs31.html`, `python3 docx_headers.py srs31.docx srs31hf.docx`, `python3 docx_fix.py srs31hf.docx srs31fix.docx`, copy it to ~/.workspace-mcp/attachments and replace the Doc content with it (google-workspace update_drive_file, source_format docx).

v3.0 files (build.py, decisions.py, oq.txt, intro.md, tail.md, fmtops.py) are kept for history.
