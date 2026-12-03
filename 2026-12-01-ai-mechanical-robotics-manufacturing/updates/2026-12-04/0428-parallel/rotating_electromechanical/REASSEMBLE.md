# Reassemble the fixed Zenodo reproduction archive

The five `rotmach-release-v3.zip.part-*` files are bytewise consecutive parts of the official CC BY 4.0 archive from Zenodo record `23105650`.

```bash
cat rotmach-release-v3.zip.part-* > rotmach-release-v3.zip
sha256sum rotmach-release-v3.zip
```

Expected size: `2,373,988` bytes. Expected SHA-256: `45a036a0013f11bc2ae094ea10ef0d6b4747831ce1d91c265cf6629fab7af1ef`. Official MD5: `cb2dc6bbba93706a99cd7c69b92d1238`.

The archive's own `MANIFEST.sha256` validates all 1,552 included files. Splitting changes no archive bytes and is only used to keep individual delivery blobs small.
