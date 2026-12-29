# Plub-Supanut Project Standard

<a href="https://github.com/Plub-Supanut/plub-standard/releases/latest"><img src="https://img.shields.io/github/v/release/Plub-Supanut/plub-standard?style=flat-square&label=release" alt="Latest release"></a>
<a href="https://github.com/Plub-Supanut/plub-standard/actions/workflows/ci.yml"><img src="https://github.com/Plub-Supanut/plub-standard/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey?style=flat-square" alt="License CC BY 4.0"></a>

มาตรฐานกลางสำหรับทุก repo ของ **Plub-Supanut** — ใช้เป็น checklist ตั้งแต่ตั้ง repo จนถึง release
เพื่อให้ทุกโปรเจกต์เปิดมาดูแล้วรู้ทันทีว่าคืออะไร ใช้ยังไง และเชื่อถือผลลัพธ์ได้

## เอกสาร

- **[GITHUB_STANDARD.md](GITHUB_STANDARD.md)** — มาตรฐานฉบับเต็ม (metadata, README, release, CI, license)
- **[docs/releases/TEMPLATE.md](docs/releases/TEMPLATE.md)** — เทมเพลต release notes (คัดลอกไปเป็น `docs/releases/vX.Y.Z.md`)

## โครงสร้าง repo

```text
GITHUB_STANDARD.md        มาตรฐานฉบับเต็ม
CHANGELOG.md              Keep a Changelog
LICENSE                   CC BY 4.0
docs/releases/            release notes (vX.Y.Z.md) + TEMPLATE.md
scripts/check.py          ตรวจ relative link · release notes · CHANGELOG
.github/                  CI, PR template, issue template
```

## หลักจำง่าย

ทุกโปรเจกต์ต้องมี **release**, ทุก release ต้องมี **notes**, ทุก repo ต้องมี **README ที่พร้อมให้คนอื่นเปิดดู**

## ใช้งาน

- ตั้ง repo ใหม่: ทำตามหัวข้อ Definition of Done ใน [GITHUB_STANDARD.md](GITHUB_STANDARD.md)
- ก่อน release: ใช้ checklist หัวข้อ Release ในเอกสารเดียวกัน
- README ทุก repo ควรมีรูปแบบเดียวกับ [ECG Field Guide](https://github.com/Plub-Supanut/ecg-field-guide): banner, badges, quick links, overview, quick start, features, structure, development, standard, attribution, license

## Release

- เวอร์ชันล่าสุด: [v1.0.0](https://github.com/Plub-Supanut/plub-standard/releases/latest) · [CHANGELOG](CHANGELOG.md) · [release notes](docs/releases/v1.0.0.md)
- กติกา: changelog + release notes ล่าสุดต้องตรงกับ tag `vX.Y.Z` ที่ latest

## License

เอกสารนี้เผยแพร่ภายใต้ [CC BY 4.0](LICENSE) — นำไปใช้หรือดัดแปลงได้ (รวมเชิงพาณิชย์) โดยอ้างที่มา Plub-Supanut

## Related

- [ECG Field Guide](https://plub-supanut.github.io/ecg/) — ตัวอย่าง repo ที่ทำตามมาตรฐานนี้
- [หน้าแรก](https://plub-supanut.github.io/)
