import pandas as pd


def json_to_csv(data, output_file="output.csv"):

    df = pd.DataFrame([data])

    df.to_csv(
        output_file,
        index=False
    )

    return output_file