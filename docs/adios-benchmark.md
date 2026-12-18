# ADIOS vs mq-deadline (OnePlus 15)

ADIOS 4.0.0-rc1 against the stock mq-deadline on the same kernel (OnePlus 15, 6.12.69), with the
scheduler switched at runtime. Rounds alternate the two schedulers, so drift and heat land on both.

| | ADIOS | mq-deadline | Change |
|---|---:|---:|---:|
| **Cold app launch, background write** (sum of 7 medians) | **9,256 ms** | 16,352 ms | **−43%** |
| YouTube | 1,826 ms | 4,716 ms | −61% |
| Calendar | 815 ms | 1,804 ms | −55% |
| Gallery | 923 ms | 2,043 ms | −55% |
| Chrome | 1,020 ms | 1,908 ms | −47% |
| Settings | 1,366 ms | 1,980 ms | −31% |
| Gmail | 1,478 ms | 2,026 ms | −27% |
| Play Store | 1,828 ms | 1,875 ms | −3% |
| **Cold app launch, no load** (sum of 7 medians) | 2,651 ms | 2,607 ms | +2% (noise) |
| **Direct read, background write**, median | **1,480 ms** | 1,876 ms | **−21%** |
| Direct read, background write, p90 | **1,887 ms** | 3,501 ms | **−46%** |
| Direct read, background write, worst | **2,100 ms** | 4,241 ms | **−50%** |
| **Direct read, no load**, median | 209 ms | 214 ms | same |
| Background writer, during launches | 246 MB/s | 272 MB/s | −10% |
| Background writer, during reads | 419 MB/s | 320 MB/s | +31% |

- **Cold launch:** app force-stopped and page cache dropped before each launch, `am start -W` total
  time, 7 apps × 6 rounds per scheduler under write load (4 rounds with no load). ADIOS was faster
  in 34 of 42 pairs (sign test p < 0.001).
- **Direct read:** 4,096 × 4 KiB `O_DIRECT` reads per sample, 30 samples per scheduler under write
  load (18 with no load). ADIOS was faster in 22 of 30 pairs (p = 0.016).
- **Background write:** `dd` writing 1 GiB to `/data`, then `sync`, in a loop.
- With no load the two are within noise (p = 0.08 for launches, p = 0.48 for reads).
- Measured on 6.12; the 5.10 to 6.6 builds run the same ADIOS 4.0.0-rc1 source, not measured here.
