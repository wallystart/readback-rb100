If the nightly job fails, it should usually be re-run, but be careful with large
backfills since they may cause duplicates. Ideally check the logs first and make
sure the source is OK before retrying, i.e. the files have landed properly.
