# Rainfall prediction around Melbourne

This Skills Network coursework notebook asks whether measurements at three Australian weather stations can predict rain the following day.

## Target and validation

The source file calls the label `RainTomorrow`. The notebook shifts the names to describe the forecast day, so the label becomes `RainToday` and the previous rain observation becomes `RainYesterday`. Season is an input. The label is excluded from the feature matrix.

After complete-case filtering, 7,557 observations remain across Melbourne, Melbourne Airport and Watsonia. A stratified 80/20 split with seed 42 gives 6,045 training observations and 1,512 test observations. Five-fold cross-validation tunes the two pipelines on the training set. The test set contains 358 rainy observations.

| Classifier | Test accuracy | Rain recall |
|---|---:|---:|
| Always predict no rain | 76.32% | 0.00% |
| Random forest | 84.46% | 51.12% |
| Logistic regression | 83.07% | 51.40% |

The random forest gets the highest overall accuracy, yet misses almost half of rainy observations. Nearby stations can share weather on the same dates across a random split. A chronological holdout across all stations would be a better test of future forecasts.

## Reproduce

Start from a fresh Python 3.12 environment in this directory.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Open [FinalProject_AUSWeather.ipynb](FinalProject_AUSWeather.ipynb) and run all cells in order. The data cell downloads the [course CSV](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/_0eYOqji3unP1tDNKWZMjg/weatherAUS-2.csv) when a local copy named `weather.csv` is absent. The notebook retains its original course attribution and exercise prompts.

## Check the experiment

Run `python verify_notebook.py` in the same environment. It executes a copy of every cell in a fresh kernel, then checks the targets against the original next-day observations, verifies that the split has no overlapping rows and compares both models to the majority baseline. Your saved notebook stays unchanged. [GitHub Actions](.github/workflows/verify.yml) also verifies the downloaded CSV against the reference checksum.
