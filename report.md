# TP07 Lab Report: Distributed Batch Processing with Hadoop MapReduce (Hadoop Streaming)

## 1. Environment & Cluster Setup
- **Operating System:** Windows 11/10 with WSL2 (Ubuntu Linux)
- **Java Version:** OpenJDK 11 (`/usr/lib/jvm/java-11-openjdk-amd64`)
- **Hadoop Version:** Apache Hadoop 3.4.2 (Pseudo-Distributed Mode)
- **HDFS NameNode URI:** `hdfs://localhost:9000`
- **Execution Engine & Streaming JAR:** Hadoop Streaming (`/opt/hadoop/share/hadoop/tools/lib/hadoop-streaming-3.4.2.jar`)

## 2. HDFS Exploration & Baseline MapReduce Jobs
- **Task 1 (HDFS):** Prepared `/user/pc/tp07/input` and `/user/pc/tp07/reference` and uploaded `wordcount.txt` and `campus_events.csv`.
- **Task 2 (WordCount):** Processed `5` input lines (`188 bytes`), producing `27` mapper records and `21` unique words (`data: 4`, `hadoop: 2`, `in: 2`, `mapreduce: 2`, and `1` for remaining words).
- **Task 3 (Campus Event Analytics):**
  - **Objective A (`department-counts`):** `Computer Science: 3`, `Mathematics: 3` (after fixing malformed timestamp on row 6), `Physics: 3`.
  - **Objective B (`event-type-counts`):** `check-in: 9`, `library-entry: 1`, `open-course: 2`.
  - **Objective C (`late-checkins`):** Extracted all 4 `check-in` records strictly after `08:15:00Z` (`08:20:00Z`, `08:22:00Z`, `08:30:00Z`, `08:40:00Z`).

## 3. Optimization Experiments & Performance Summary

| Experiment | Configuration | Input Size | Mappers | Reducers | Execution Time | Key Observations |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Baseline** | Department counts (`reduces=1`) | 731 B | 1 | 1 | ~2.5 s | Single `part-00000` (`43 B`), sorted output |
| **Exp A** | Multi-reducer (`mapreduce.job.reduces=2`) | 731 B | 1 | 2 | ~2.7 s | Split into `part-00000` (`29 B`) & `part-00001` (`14 B`) via HashPartitioner; identical totals |
| **Exp B** | With Combiner (`-combiner campus_reducer.py`) | 731 B | 1 | 1 | ~2.6 s | Pre-aggregated map outputs locally before shuffle; identical totals |
| **Exp C** | Map-only (`mapreduce.job.reduces=0`) | 731 B | 1 | 0 | ~2.2 s | Direct `part-00000` (`165 B`) without Shuffle/Sort; preserves original record order |
| **Exp D** | Scaled dataset (`10,000` rows) | 546,135 B (~533 KB) | 1 | 1 | **7.241 s** (`user: 14.87s`, `sys: 1.63s`) | Single HDFS block (`<128 MB`), `Bytes Written=75 B` (`Biology: 660`, `Chemistry: 638`, `Computer Science: 684`, `Mathematics: 677`, `Physics: 642`) |

## 4. Conceptual Analysis & Troubleshooting
- **Data Locality & Parallelism:** Because `campus_events_large.csv` (`546,135 bytes`) is well below the default `128 MB` HDFS block size, Hadoop created `1` split and ran `1` Mapper; larger multi-block files trigger parallel Mappers.
- **Reducers & Partitioning:** Setting `mapreduce.job.reduces=2` partitions keys across two output files while keeping identical keys together and preserving total counts.
- **Combiners & Map-Only Jobs:** Combiners reduce shuffle traffic for associative/commutative aggregations, while Map-only jobs (`reduces=0`) skip Shuffle/Sort for pure filtering or projection tasks.
- **Troubleshooting Summary:** Configured `JAVA_HOME` in `hadoop-env.sh`, excluded `*-sources.jar` when locating `hadoop-streaming-3.4.2.jar`, stripped Windows `\r` line endings (`sed -i 's/\r$//'`), fixed the `adoop` typo, and repaired malformed timestamps (`T10:08:` → `T08:`) in `campus_events.csv`.
