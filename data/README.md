# Dataset: CIC-IDS2017

The original source is the Canadian Institute for Cybersecurity, University of New Brunswick: https://www.unb.ca/cic/datasets/ids-2017.html.

The experiment was run using a **supplied, processed metadata-free Parquet edition** (`archive.zip`, 237,925,705 bytes), containing these eight files:

- `Benign-Monday-no-metadata.parquet`
- `Botnet-Friday-no-metadata.parquet`
- `Bruteforce-Tuesday-no-metadata.parquet`
- `DDoS-Friday-no-metadata.parquet`
- `DoS-Wednesday-no-metadata.parquet`
- `Infiltration-Thursday-no-metadata.parquet`
- `Portscan-Friday-no-metadata.parquet`
- `WebAttacks-Thursday-no-metadata.parquet`

SHA-256 of the exact supplied archive:

```text
26483cdbf9128e4689e0a6907e8f3c4a1d36541bf186021a253c14026282a0e5
```

The upstream site documents the source dataset, but its raw CSV distribution is not identical to this processed archive. Exact conversion provenance was not independently verified. Use the supplied course/project copy to reproduce the notebook precisely; the raw archive is deliberately omitted from GitHub.

For Colab, upload `archive.zip` to `MyDrive/dataset/`. The complete Parts A–D notebook loads the Parquet members directly from the archive in its Part A cells. No external scanning or network interaction is required.

The results archive for Parts A–C contains the already prepared model arrays and split manifest required to run Part D independently of the raw archive.
