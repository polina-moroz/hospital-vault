# SRS v3.0 build

Google Doc: https://docs.google.com/document/d/1dAT9i8s5YOmXfNCphIcuPbk4SFXOG994enDUdFBti7Q/edit (copy of SRS v2.4, content replaced).

- Sections 1-2: [intro.md](intro.md), written by hand.
- Section 3: generated from hospital_ba live/pages 00-16 by [build.py](build.py): status and WBS tags dropped, internal links turned into plain text, page definitions collected into 1.3.
- Sections 4-9: [tail.md](tail.md), rewritten by hand; [TBD] and [Phase 2] marks. Appendix A from [srs-v2.4-source.md](srs-v2.4-source.md).
- Section 3 rules whose exact ID has an open question get a [TBD] mark.

Rebuild: `bash .claude/hooks/kit-python.sh "<this folder>/build.py" <hospital_ba>/live/pages "<this folder>/srs-v2.4-source.md" "<this folder>/intro.md" (tail.md is read from the same folder) <out.md>`, then upload the result to the same Doc.

Header and footer of v2.4 (Confidential, page numbers) are lost after the upload.

Open questions of section 3 are filtered by [decisions.py](decisions.py) against [oq.txt](oq.txt) (the question list of the pages as of 2026-12-11): K kept, D dropped, R turned into a statement under "Details". When the pages' open questions change, regenerate oq.txt and update decisions.py. "To confirm with the client" blocks are not carried into the SRS. Title, page breaks before top sections and the header are set in the Doc after each upload.
