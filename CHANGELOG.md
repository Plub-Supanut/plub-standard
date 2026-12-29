# Changelog

All notable changes to the **Plub-Supanut Project Standard** are documented in this file.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) ·
Versioning: [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `docs/releases/TEMPLATE.md` — เทมเพลต release notes ที่ `GITHUB_STANDARD.md` อ้างถึง
- `scripts/check.py` + `.github/workflows/ci.yml` — ตรวจ relative link, release notes ครบทุก tag และ CHANGELOG
- `.editorconfig`, `.gitattributes`, PR template, issue template (ข้อเสนอปรับมาตรฐาน)
- badges (release · CI · license) และส่วนโครงสร้าง repo ใน README

### Fixed
- ลิงก์ `docs/releases/TEMPLATE.md` ในหัวข้อ release checklist ชี้ไฟล์ที่ไม่มีอยู่จริง

## [1.0.0] — 2026-12-29

First public release.

### Added
- `GITHUB_STANDARD.md` — มาตรฐานกลาง 11 หัวข้อ: หลักการ 5 ข้อ · Definition of Done · metadata · README blueprint · versioning & release policy · commit/branch/PR · repo page · งานเนื้อหา medical/education · automation · checklist repo ใหม่ · นิยามของ "เสร็จ"
- `README.md` — ทางเข้าและหลักจำง่าย
- `LICENSE` — CC BY 4.0

[1.0.0]: https://github.com/Plub-Supanut/plub-standard/releases/tag/v1.0.0
