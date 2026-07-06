import os
import sys

import pandas as pd
pd.set_option("display.max_columns", 1000)
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

DATASET = "minerals_database.csv"

OUTPUT_1 = "images/vis.jpg"
OUTPUT_1_ZOOM = "images/viszoomed.jpg"
OUTPUT_2 = "images/mva.jpg"
OUTPUT_3 = "images/lr.jpg"

# Loading Dataset
def load_dataset():
    if not os.path.isfile(DATASET):
        print('The mineral database file is not in the current working directory, please fix and try again.')
        sys.exit()
    df = pd.read_csv(DATASET)
    print(df.info(memory_usage=False, show_counts=False))

    return df



# Cleaning Data
def clean_data(df):
    ## Analysis
    print(df.info(memory_usage=False))
    print('-' * 40)
    print(df.describe())

    ## Cleaning
    mass_volume=df[
        (df['Molar Mass'] > 0) 
        & (df['Molar Volume'] > 0)
    ] # Masked database copy for Statistical Analysis & Visualisation

    density=df[
        (df['Calculated Density'] > 0) 
        & (df['Refractive Index'] >= 1) 
        & (df['Mohs Hardness'] >= 1) 
        & (df['Mohs Hardness'] <= 10)
        ] # Masked database copy for Multivariable Analysis

    return mass_volume, density

def print_statistics(series, name):

    print(f"\n{name}")

    print(f"Mean: {np.mean(series):.3f}")
    print(f"Median: {np.median(series):.3f}")
    print(f"Standard deviation: {np.std(series):.3f}")
    print(f"Minimum: {np.min(series):.3f}")
    print(f"Maximum: {np.max(series):.3f}")


# Visualisation
def plot_mass_vs_volume(df):
    fig, ax = plt.subplots()
    ax.scatter(df['Molar Mass'],df['Molar Volume'], 3)

    ax.set_title("Mass vs Volume")
    ax.set_xlabel('Molar Mass (g/mol)')
    ax.set_ylabel('Molar Volume (m\u00b3/mol)')
    ax.axis([0, 15000, 0, 2])

    fig.savefig(OUTPUT_1)

    fig, ax = plt.subplots()
    ax.scatter(df['Molar Mass'],df['Molar Volume'], 3)

    ax.set_title("Mass vs Volume")
    ax.set_xlabel('Molar Mass (g/mol)')
    ax.set_ylabel('Molar Volume (m\u00b3/mol)')
    ax.axis([0, 4000, 0, 0.5])

    fig.savefig(OUTPUT_1_ZOOM)

    print("Scatterplots generated successfully, jpeg output in current directory")



# Multivariable Analysis
def plot_density_vs_refractive(df):
    fig, ax = plt.subplots(figsize=(20, 10))
    scatter = ax.scatter(df['Calculated Density'],df['Refractive Index'], s=75, c=df['Mohs Hardness'], alpha=0.8)

    ax.set_title("Density vs Refractive Index coloured by Mohs Hardness", size=28)
    ax.set_xlabel('Density (g/cm\u00b3)', size=20)
    ax.set_ylabel('Refractive Index', size=20)
    ax.axis([0, 15, 1, 3.5])
    ax.tick_params(axis='both', which='major', length=10, width=2, labelsize=14)

    cbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label('Mohs Hardness', size=20)

    fig.savefig(OUTPUT_2, dpi=300)

    print("Scatterplot generated successfully, jpeg output in current directory")



# Linear Regression
def regression_analysis(df):
    result = stats.linregress(df['Calculated Density'], df['Refractive Index'])
    print("Slope: ", result.slope)
    print("Intercept: ", result.intercept)
    print("R-Value: ", result.rvalue)
    print("P-Value: ", result.pvalue)

    fig, ax = plt.subplots(figsize=(20, 10))
    scatter = ax.scatter(df['Calculated Density'],df['Refractive Index'], s=75, c=df['Mohs Hardness'], alpha=0.8)

    x_line = np.linspace(0, 15, 100)
    y_line = result.slope * x_line + result.intercept
    ax.plot(x_line, y_line, color='red', linewidth=2)

    ax.set_title("Density vs Refractive Index coloured by Mohs Hardness", size=28)
    ax.set_xlabel('Density (g/cm\u00b3)', size=20)
    ax.set_ylabel('Refractive Index', size=20)
    ax.axis([0, 15, 1, 3.5])
    ax.tick_params(axis='both', which='major', length=10, width=2, labelsize=14)

    plt.figtext(0.6, 0.78, f"Slope: {result.slope:.3f} \nIntercept: {result.intercept:.3f} \nR-Value: {result.rvalue:.3f} \nP-Value {result.pvalue:.3e}", size="x-large", c="red")

    cbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label('Mohs Hardness', size=20)

    fig.savefig(OUTPUT_3, dpi=300)

    print("Scatterplot generated successfully, jpeg output in current directory")



def main():

    print('-' * 40 + "\n Loading Dataset \n" + '-' * 40)
    df = load_dataset()

    print('-' * 40 + "\n Cleaning Data \n" + '-' * 40)
    df_mass, df_density = clean_data(df)

    print('-' * 40 + "\n Statistical Analysis \n" + '-' * 40)
    print_statistics(df_mass["Molar Mass"], "Molar Mass")
    print_statistics(df_mass["Molar Volume"], "Molar Volume")

    print('-' * 40 + "\n Visualisation \n" + '-' * 40)
    plot_mass_vs_volume(df_mass)

    print('-' * 40 + "\n Multivariable Analysis \n" + '-' * 40)
    plot_density_vs_refractive(df_density)

    print('-' * 40 + "\n Linear Regression \n" + '-' * 40)
    regression_analysis(df_density)

if __name__ == "__main__":
    main()