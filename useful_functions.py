# useful_functions.py

def load_data(filepath):
    import pandas as pd
    df = pd.read_csv(filepath)
    return df

def independent_ttest(group1, group2):
    from scipy import stats
    t, p = stats.ttest_ind(group1, group2)
    return t, p

def paired_ttest(before, after):
    from scipy import stats
    t, p = stats.ttest_rel(before, after)
    return t, p

def check_normality(data):
    from scipy import stats
    stat, p = stats.shapiro(data)
    return stat, p

def plot_group_comparison(df, x, y):
    import seaborn as sns
    import matplotlib.pyplot as plt
    sns.boxplot(data=df, x=x, y=y)
    sns.swarmplot(data=df, x=x, y=y, color="black")
    plt.show()
