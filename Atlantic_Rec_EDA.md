# Atlantic Recordings analysis for Spanish top 50 songs


# Background and Context:
The Spanish music market shows unique traits:
-  Strong influence of Latin & regional genres
-  High sensitivity to release freshness
-  Faster playlist rotation compared to UK/US
-  Distinct listener behavior around explicit vs clean content    maturity


# For Atlantic Recording Corporation, understanding content lifecycle behavior in Spain is crucial for:
-  Release timing optimization
-  Marketing intensity planning
-  Catalog vs fresh release balance
-  Playlist rotation strategy

# Problem Statement
Despite having daily Top 50 playlist data, Atlantic lacks insights into:
-  How long songs typically survive on Spain's Top 50
-  Whether Spanish playlists favor fresh releases or mature tracks
-  How song attributes affect entry speed and exit rate
-  Whether explicit content matures differently than clean content
-  How album vs single tracks behave across their lifecycle

# Dataset Fields Description:
- Column          -  Description
- date            - Date of playlist snapshot
- position        - Playlist rank (1–50)
- song            - Song title
- artist          - Artist(s)
- popularity      - Popularity score from Atlantic API
- duration_ms     - Song duration (milliseconds)
- album_type      - Single / Album
- total_tracks    - Number of tracks in album
- is_explicit     - Explicit content flag
- album_cover_url - Album artwork URL




# **Phase 1 - Data loading and validation**
## Understand the dataset, check quality, fix duplicates, date   format, and data types.

### Load the dataset


```python
# Importing Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt

# Load dataset
df=pd.read_csv('/content/Atlantic_Spain.csv')

```


```python
# Read df
df.head()
```





  <div id="df-cc209063-c25c-48da-9cc8-1b4c8cc0d31f" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>position</th>
      <th>song</th>
      <th>artist</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>album_type</th>
      <th>total_tracks</th>
      <th>is_explicit</th>
      <th>album_cover_url</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>18-05-2024</td>
      <td>1</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>84</td>
      <td>190909</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273c3f5b9...</td>
    </tr>
    <tr>
      <th>1</th>
      <td>18-05-2024</td>
      <td>2</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>83</td>
      <td>187986</td>
      <td>album</td>
      <td>11</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273daab36...</td>
    </tr>
    <tr>
      <th>2</th>
      <td>18-05-2024</td>
      <td>3</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>81</td>
      <td>170785</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273bd6bbd...</td>
    </tr>
    <tr>
      <th>3</th>
      <td>18-05-2024</td>
      <td>4</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>96</td>
      <td>194543</td>
      <td>single</td>
      <td>3</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734d6cf0...</td>
    </tr>
    <tr>
      <th>4</th>
      <td>18-05-2024</td>
      <td>5</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>91</td>
      <td>189668</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273f40467...</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-cc209063-c25c-48da-9cc8-1b4c8cc0d31f')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-cc209063-c25c-48da-9cc8-1b4c8cc0d31f button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-cc209063-c25c-48da-9cc8-1b4c8cc0d31f');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>





```python
df.shape
```




    (27800, 10)




```python
df.columns
```




    Index(['date', 'position', 'song', 'artist', 'popularity', 'duration_ms',
           'album_type', 'total_tracks', 'is_explicit', 'album_cover_url'],
          dtype='object')




```python
df.info()
```

    <class 'pandas.core.frame.DataFrame'>
    RangeIndex: 27800 entries, 0 to 27799
    Data columns (total 10 columns):
     #   Column           Non-Null Count  Dtype 
    ---  ------           --------------  ----- 
     0   date             27800 non-null  object
     1   position         27800 non-null  int64 
     2   song             27800 non-null  object
     3   artist           27800 non-null  object
     4   popularity       27800 non-null  int64 
     5   duration_ms      27800 non-null  int64 
     6   album_type       27800 non-null  object
     7   total_tracks     27800 non-null  int64 
     8   is_explicit      27800 non-null  bool  
     9   album_cover_url  27800 non-null  object
    dtypes: bool(1), int64(4), object(5)
    memory usage: 1.9+ MB



```python
df.describe()
```





  <div id="df-83e80212-6b88-4861-9e84-bae1c39120f4" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>position</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>total_tracks</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>count</th>
      <td>27800.000000</td>
      <td>27800.000000</td>
      <td>27800.000000</td>
      <td>27800.000000</td>
    </tr>
    <tr>
      <th>mean</th>
      <td>25.500000</td>
      <td>81.123957</td>
      <td>197473.678237</td>
      <td>7.202554</td>
    </tr>
    <tr>
      <th>std</th>
      <td>14.431129</td>
      <td>10.088455</td>
      <td>43371.454913</td>
      <td>7.683734</td>
    </tr>
    <tr>
      <th>min</th>
      <td>1.000000</td>
      <td>0.000000</td>
      <td>90613.000000</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <th>25%</th>
      <td>13.000000</td>
      <td>76.000000</td>
      <td>168594.000000</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <th>50%</th>
      <td>25.500000</td>
      <td>82.000000</td>
      <td>191254.000000</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <th>75%</th>
      <td>38.000000</td>
      <td>87.000000</td>
      <td>218119.000000</td>
      <td>15.000000</td>
    </tr>
    <tr>
      <th>max</th>
      <td>50.000000</td>
      <td>100.000000</td>
      <td>555071.000000</td>
      <td>49.000000</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-83e80212-6b88-4861-9e84-bae1c39120f4')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-83e80212-6b88-4861-9e84-bae1c39120f4 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-83e80212-6b88-4861-9e84-bae1c39120f4');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>





```python
df.describe(include='all')
```





  <div id="df-842004aa-7065-4107-9f79-fe67bf824bec" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>position</th>
      <th>song</th>
      <th>artist</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>album_type</th>
      <th>total_tracks</th>
      <th>is_explicit</th>
      <th>album_cover_url</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>count</th>
      <td>27800</td>
      <td>27800.000000</td>
      <td>27800</td>
      <td>27800</td>
      <td>27800.000000</td>
      <td>27800.000000</td>
      <td>27800</td>
      <td>27800.000000</td>
      <td>27800</td>
      <td>27800</td>
    </tr>
    <tr>
      <th>unique</th>
      <td>555</td>
      <td>NaN</td>
      <td>545</td>
      <td>306</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>2</td>
      <td>NaN</td>
      <td>2</td>
      <td>419</td>
    </tr>
    <tr>
      <th>top</th>
      <td>01-03-2025</td>
      <td>NaN</td>
      <td>La Bachata</td>
      <td>Myke Towers</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>single</td>
      <td>NaN</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2737b1fc5...</td>
    </tr>
    <tr>
      <th>freq</th>
      <td>100</td>
      <td>NaN</td>
      <td>539</td>
      <td>1232</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>16041</td>
      <td>NaN</td>
      <td>16143</td>
      <td>659</td>
    </tr>
    <tr>
      <th>mean</th>
      <td>NaN</td>
      <td>25.500000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>81.123957</td>
      <td>197473.678237</td>
      <td>NaN</td>
      <td>7.202554</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>std</th>
      <td>NaN</td>
      <td>14.431129</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>10.088455</td>
      <td>43371.454913</td>
      <td>NaN</td>
      <td>7.683734</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>min</th>
      <td>NaN</td>
      <td>1.000000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>0.000000</td>
      <td>90613.000000</td>
      <td>NaN</td>
      <td>1.000000</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>25%</th>
      <td>NaN</td>
      <td>13.000000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>76.000000</td>
      <td>168594.000000</td>
      <td>NaN</td>
      <td>1.000000</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>50%</th>
      <td>NaN</td>
      <td>25.500000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>82.000000</td>
      <td>191254.000000</td>
      <td>NaN</td>
      <td>1.000000</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>75%</th>
      <td>NaN</td>
      <td>38.000000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>87.000000</td>
      <td>218119.000000</td>
      <td>NaN</td>
      <td>15.000000</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>max</th>
      <td>NaN</td>
      <td>50.000000</td>
      <td>NaN</td>
      <td>NaN</td>
      <td>100.000000</td>
      <td>555071.000000</td>
      <td>NaN</td>
      <td>49.000000</td>
      <td>NaN</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-842004aa-7065-4107-9f79-fe67bf824bec')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-842004aa-7065-4107-9f79-fe67bf824bec button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-842004aa-7065-4107-9f79-fe67bf824bec');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>





```python
df.isnull().sum()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>0</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>date</th>
      <td>0</td>
    </tr>
    <tr>
      <th>position</th>
      <td>0</td>
    </tr>
    <tr>
      <th>song</th>
      <td>0</td>
    </tr>
    <tr>
      <th>artist</th>
      <td>0</td>
    </tr>
    <tr>
      <th>popularity</th>
      <td>0</td>
    </tr>
    <tr>
      <th>duration_ms</th>
      <td>0</td>
    </tr>
    <tr>
      <th>album_type</th>
      <td>0</td>
    </tr>
    <tr>
      <th>total_tracks</th>
      <td>0</td>
    </tr>
    <tr>
      <th>is_explicit</th>
      <td>0</td>
    </tr>
    <tr>
      <th>album_cover_url</th>
      <td>0</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
df.duplicated().sum()
```




    np.int64(15)




```python
# df[df.duplicated()]
```


```python
df["date"] = pd.to_datetime(
    df["date"],
    format="%d-%m-%Y",
    errors="coerce"
)
```


```python
df['date'].dtypes
```




    dtype('<M8[ns]')




```python
df['date'].min()
```




    Timestamp('2024-05-18 00:00:00')




```python
df['date'].max()
```




    Timestamp('2025-11-27 00:00:00')




```python
daily_counts = df.groupby('date').size()
```


```python
daily_counts.value_counts().sort_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>50</th>
      <td>554</td>
    </tr>
    <tr>
      <th>100</th>
      <td>1</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
daily_counts[daily_counts!= 50]
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>0</th>
    </tr>
    <tr>
      <th>date</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>2025-03-01</th>
      <td>100</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
position_duplicate=df.duplicated(subset=['date','position'],keep=False)
```


```python
df[position_duplicate].sort_values(['date','position'])
```





  <div id="df-e5090670-74c8-444a-879c-0d2e525d1f50" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>position</th>
      <th>song</th>
      <th>artist</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>album_type</th>
      <th>total_tracks</th>
      <th>is_explicit</th>
      <th>album_cover_url</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>14350</th>
      <td>2025-03-01</td>
      <td>1</td>
      <td>FARDOS</td>
      <td>JC Reyes &amp; De La Ghetto</td>
      <td>78</td>
      <td>183335</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b27344d0e1...</td>
    </tr>
    <tr>
      <th>14400</th>
      <td>2025-03-01</td>
      <td>1</td>
      <td>FARDOS</td>
      <td>JC Reyes &amp; De La Ghetto</td>
      <td>79</td>
      <td>183335</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b27344d0e1...</td>
    </tr>
    <tr>
      <th>14351</th>
      <td>2025-03-01</td>
      <td>2</td>
      <td>Manos Rotas</td>
      <td>DELLAFUENTE &amp; Morad</td>
      <td>85</td>
      <td>168594</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2731a176d...</td>
    </tr>
    <tr>
      <th>14401</th>
      <td>2025-03-01</td>
      <td>2</td>
      <td>Manos Rotas</td>
      <td>DELLAFUENTE &amp; Morad</td>
      <td>85</td>
      <td>168594</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2731a176d...</td>
    </tr>
    <tr>
      <th>14352</th>
      <td>2025-03-01</td>
      <td>3</td>
      <td>LA FALDA</td>
      <td>Myke Towers</td>
      <td>94</td>
      <td>174229</td>
      <td>album</td>
      <td>23</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273c75c05...</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>14447</th>
      <td>2025-03-01</td>
      <td>48</td>
      <td>Tacos Gucci</td>
      <td>Anuel AA</td>
      <td>84</td>
      <td>207157</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734b021a...</td>
    </tr>
    <tr>
      <th>14398</th>
      <td>2025-03-01</td>
      <td>49</td>
      <td>Tacos Gucci</td>
      <td>Anuel AA</td>
      <td>84</td>
      <td>207157</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734b021a...</td>
    </tr>
    <tr>
      <th>14448</th>
      <td>2025-03-01</td>
      <td>49</td>
      <td>NO PIENSO LLAMAR</td>
      <td>Soge Culebra</td>
      <td>70</td>
      <td>198352</td>
      <td>album</td>
      <td>13</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273890db8...</td>
    </tr>
    <tr>
      <th>14399</th>
      <td>2025-03-01</td>
      <td>50</td>
      <td>TU$$I (with Dei V)</td>
      <td>YOVNGCHIMI</td>
      <td>76</td>
      <td>163200</td>
      <td>album</td>
      <td>16</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2737f78a2...</td>
    </tr>
    <tr>
      <th>14449</th>
      <td>2025-03-01</td>
      <td>50</td>
      <td>TU$$I (with Dei V)</td>
      <td>YOVNGCHIMI</td>
      <td>76</td>
      <td>163200</td>
      <td>album</td>
      <td>16</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2737f78a2...</td>
    </tr>
  </tbody>
</table>
<p>100 rows × 10 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-e5090670-74c8-444a-879c-0d2e525d1f50')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-e5090670-74c8-444a-879c-0d2e525d1f50 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-e5090670-74c8-444a-879c-0d2e525d1f50');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>





```python
df.groupby('date')['position'].nunique().value_counts()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
    <tr>
      <th>position</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>50</th>
      <td>555</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
all_dates = pd.date_range(
    start=df["date"].min(),
    end=df["date"].max(),
    freq="D"
)

missing_dates = all_dates.difference(df["date"].unique())

missing_dates
```




    DatetimeIndex(['2025-03-14', '2025-03-25', '2025-07-11', '2025-08-13'], dtype='datetime64[ns]', freq=None)




```python
march_1=df[df['date']=='2025-03-01']

march_1
```





  <div id="df-623d15ea-7c1d-4a54-b1f3-7ba42736a03d" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>position</th>
      <th>song</th>
      <th>artist</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>album_type</th>
      <th>total_tracks</th>
      <th>is_explicit</th>
      <th>album_cover_url</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>14350</th>
      <td>2025-03-01</td>
      <td>1</td>
      <td>FARDOS</td>
      <td>JC Reyes &amp; De La Ghetto</td>
      <td>78</td>
      <td>183335</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b27344d0e1...</td>
    </tr>
    <tr>
      <th>14351</th>
      <td>2025-03-01</td>
      <td>2</td>
      <td>Manos Rotas</td>
      <td>DELLAFUENTE &amp; Morad</td>
      <td>85</td>
      <td>168594</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2731a176d...</td>
    </tr>
    <tr>
      <th>14352</th>
      <td>2025-03-01</td>
      <td>3</td>
      <td>LA FALDA</td>
      <td>Myke Towers</td>
      <td>94</td>
      <td>174229</td>
      <td>album</td>
      <td>23</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273c75c05...</td>
    </tr>
    <tr>
      <th>14353</th>
      <td>2025-03-01</td>
      <td>4</td>
      <td>X'CLUSIVO</td>
      <td>Gonzy</td>
      <td>81</td>
      <td>175586</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2730d794d...</td>
    </tr>
    <tr>
      <th>14354</th>
      <td>2025-03-01</td>
      <td>5</td>
      <td>LUNA</td>
      <td>Feid</td>
      <td>97</td>
      <td>196800</td>
      <td>album</td>
      <td>10</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273f1aad8...</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>14445</th>
      <td>2025-03-01</td>
      <td>46</td>
      <td>PERREO LENTO</td>
      <td>Chris Jedi &amp; Gaby Music &amp; Dei V</td>
      <td>73</td>
      <td>156640</td>
      <td>single</td>
      <td>5</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273a65227...</td>
    </tr>
    <tr>
      <th>14446</th>
      <td>2025-03-01</td>
      <td>47</td>
      <td>Holanda</td>
      <td>Jhayco</td>
      <td>86</td>
      <td>231693</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273cd2ceb...</td>
    </tr>
    <tr>
      <th>14447</th>
      <td>2025-03-01</td>
      <td>48</td>
      <td>Tacos Gucci</td>
      <td>Anuel AA</td>
      <td>84</td>
      <td>207157</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734b021a...</td>
    </tr>
    <tr>
      <th>14448</th>
      <td>2025-03-01</td>
      <td>49</td>
      <td>NO PIENSO LLAMAR</td>
      <td>Soge Culebra</td>
      <td>70</td>
      <td>198352</td>
      <td>album</td>
      <td>13</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273890db8...</td>
    </tr>
    <tr>
      <th>14449</th>
      <td>2025-03-01</td>
      <td>50</td>
      <td>TU$$I (with Dei V)</td>
      <td>YOVNGCHIMI</td>
      <td>76</td>
      <td>163200</td>
      <td>album</td>
      <td>16</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2737f78a2...</td>
    </tr>
  </tbody>
</table>
<p>100 rows × 10 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-623d15ea-7c1d-4a54-b1f3-7ba42736a03d')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-623d15ea-7c1d-4a54-b1f3-7ba42736a03d button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-623d15ea-7c1d-4a54-b1f3-7ba42736a03d');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_f1426fa8-4529-4e3a-92c1-f15dd3072353">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('march_1')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_f1426fa8-4529-4e3a-92c1-f15dd3072353 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('march_1');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
march_1.shape
```




    (100, 10)




```python
march_1['position'].value_counts().sort_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
    <tr>
      <th>position</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>2</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2</td>
    </tr>
    <tr>
      <th>5</th>
      <td>2</td>
    </tr>
    <tr>
      <th>6</th>
      <td>2</td>
    </tr>
    <tr>
      <th>7</th>
      <td>2</td>
    </tr>
    <tr>
      <th>8</th>
      <td>2</td>
    </tr>
    <tr>
      <th>9</th>
      <td>2</td>
    </tr>
    <tr>
      <th>10</th>
      <td>2</td>
    </tr>
    <tr>
      <th>11</th>
      <td>2</td>
    </tr>
    <tr>
      <th>12</th>
      <td>2</td>
    </tr>
    <tr>
      <th>13</th>
      <td>2</td>
    </tr>
    <tr>
      <th>14</th>
      <td>2</td>
    </tr>
    <tr>
      <th>15</th>
      <td>2</td>
    </tr>
    <tr>
      <th>16</th>
      <td>2</td>
    </tr>
    <tr>
      <th>17</th>
      <td>2</td>
    </tr>
    <tr>
      <th>18</th>
      <td>2</td>
    </tr>
    <tr>
      <th>19</th>
      <td>2</td>
    </tr>
    <tr>
      <th>20</th>
      <td>2</td>
    </tr>
    <tr>
      <th>21</th>
      <td>2</td>
    </tr>
    <tr>
      <th>22</th>
      <td>2</td>
    </tr>
    <tr>
      <th>23</th>
      <td>2</td>
    </tr>
    <tr>
      <th>24</th>
      <td>2</td>
    </tr>
    <tr>
      <th>25</th>
      <td>2</td>
    </tr>
    <tr>
      <th>26</th>
      <td>2</td>
    </tr>
    <tr>
      <th>27</th>
      <td>2</td>
    </tr>
    <tr>
      <th>28</th>
      <td>2</td>
    </tr>
    <tr>
      <th>29</th>
      <td>2</td>
    </tr>
    <tr>
      <th>30</th>
      <td>2</td>
    </tr>
    <tr>
      <th>31</th>
      <td>2</td>
    </tr>
    <tr>
      <th>32</th>
      <td>2</td>
    </tr>
    <tr>
      <th>33</th>
      <td>2</td>
    </tr>
    <tr>
      <th>34</th>
      <td>2</td>
    </tr>
    <tr>
      <th>35</th>
      <td>2</td>
    </tr>
    <tr>
      <th>36</th>
      <td>2</td>
    </tr>
    <tr>
      <th>37</th>
      <td>2</td>
    </tr>
    <tr>
      <th>38</th>
      <td>2</td>
    </tr>
    <tr>
      <th>39</th>
      <td>2</td>
    </tr>
    <tr>
      <th>40</th>
      <td>2</td>
    </tr>
    <tr>
      <th>41</th>
      <td>2</td>
    </tr>
    <tr>
      <th>42</th>
      <td>2</td>
    </tr>
    <tr>
      <th>43</th>
      <td>2</td>
    </tr>
    <tr>
      <th>44</th>
      <td>2</td>
    </tr>
    <tr>
      <th>45</th>
      <td>2</td>
    </tr>
    <tr>
      <th>46</th>
      <td>2</td>
    </tr>
    <tr>
      <th>47</th>
      <td>2</td>
    </tr>
    <tr>
      <th>48</th>
      <td>2</td>
    </tr>
    <tr>
      <th>49</th>
      <td>2</td>
    </tr>
    <tr>
      <th>50</th>
      <td>2</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
# Copy of the raw dataset
df_clean = df.copy()

# Remove exact duplicate rows
df_clean = df_clean.drop_duplicates()

# Flag the abnormal snapshot date
snapshot_date = pd.Timestamp("2025-03-01")

# Create a dataset excluding the abnormal date for
# analyses requiring reliable daily playlist snapshots
df_daily = df_clean[
    df_clean["date"] != snapshot_date
].copy()

# Sort chronologically and by rank
df_daily = df_daily.sort_values(
    ["date", "position"]
).reset_index(drop=True)
```


```python
df_clean.duplicated().sum()
```




    np.int64(0)




```python
df_daily.groupby('date').size().value_counts()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>50</th>
      <td>554</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
df.isnull().sum()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>0</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>date</th>
      <td>0</td>
    </tr>
    <tr>
      <th>position</th>
      <td>0</td>
    </tr>
    <tr>
      <th>song</th>
      <td>0</td>
    </tr>
    <tr>
      <th>artist</th>
      <td>0</td>
    </tr>
    <tr>
      <th>popularity</th>
      <td>0</td>
    </tr>
    <tr>
      <th>duration_ms</th>
      <td>0</td>
    </tr>
    <tr>
      <th>album_type</th>
      <td>0</td>
    </tr>
    <tr>
      <th>total_tracks</th>
      <td>0</td>
    </tr>
    <tr>
      <th>is_explicit</th>
      <td>0</td>
    </tr>
    <tr>
      <th>album_cover_url</th>
      <td>0</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
df_daily.groupby(['date','position']).size().value_counts()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>27700</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
df_daily["duration_min"] = round((
    df_daily["duration_ms"] / 60000),2
)
```


```python
df_daily["day_name"] = df_daily["date"].dt.day_name()
```


```python
df_daily["year"] = df_daily["date"].dt.year

df_daily["month"] = df_daily["date"].dt.month

df_daily["year_month"] = (df_daily["date"].dt.to_period("M")
)
```


```python
def rank_category(position):

    if position <= 10:
        return "Top 10"

    elif position <= 20:
        return "Top 20"

    elif position <= 30:
        return "Top 30"

    elif position <= 40:
        return "Top 40"

    else:
        return "Top 50"
```


```python
df_daily["rank_category"] = (
    df_daily["position"].apply(rank_category)
)
```


```python
df_daily
```





  <div id="df-e6d4a1ce-1b18-454d-ae92-6d77c99651bf" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>position</th>
      <th>song</th>
      <th>artist</th>
      <th>popularity</th>
      <th>duration_ms</th>
      <th>album_type</th>
      <th>total_tracks</th>
      <th>is_explicit</th>
      <th>album_cover_url</th>
      <th>duration_min</th>
      <th>day_name</th>
      <th>year</th>
      <th>month</th>
      <th>year_month</th>
      <th>rank_category</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2024-05-18</td>
      <td>1</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>84</td>
      <td>190909</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273c3f5b9...</td>
      <td>3.18</td>
      <td>Saturday</td>
      <td>2024</td>
      <td>5</td>
      <td>2024-05</td>
      <td>Top 10</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2024-05-18</td>
      <td>2</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>83</td>
      <td>187986</td>
      <td>album</td>
      <td>11</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273daab36...</td>
      <td>3.13</td>
      <td>Saturday</td>
      <td>2024</td>
      <td>5</td>
      <td>2024-05</td>
      <td>Top 10</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2024-05-18</td>
      <td>3</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>81</td>
      <td>170785</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273bd6bbd...</td>
      <td>2.85</td>
      <td>Saturday</td>
      <td>2024</td>
      <td>5</td>
      <td>2024-05</td>
      <td>Top 10</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2024-05-18</td>
      <td>4</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>96</td>
      <td>194543</td>
      <td>single</td>
      <td>3</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734d6cf0...</td>
      <td>3.24</td>
      <td>Saturday</td>
      <td>2024</td>
      <td>5</td>
      <td>2024-05</td>
      <td>Top 10</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2024-05-18</td>
      <td>5</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>91</td>
      <td>189668</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273f40467...</td>
      <td>3.16</td>
      <td>Saturday</td>
      <td>2024</td>
      <td>5</td>
      <td>2024-05</td>
      <td>Top 10</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>27695</th>
      <td>2025-11-27</td>
      <td>46</td>
      <td>Celine (with Kidd Keo)</td>
      <td>Ghost Killer Track &amp; Kidd Keo</td>
      <td>73</td>
      <td>176017</td>
      <td>single</td>
      <td>1</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273892224...</td>
      <td>2.93</td>
      <td>Thursday</td>
      <td>2025</td>
      <td>11</td>
      <td>2025-11</td>
      <td>Top 50</td>
    </tr>
    <tr>
      <th>27696</th>
      <td>2025-11-27</td>
      <td>47</td>
      <td>Vacile</td>
      <td>Yan Block</td>
      <td>78</td>
      <td>140239</td>
      <td>single</td>
      <td>1</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273b7a46e...</td>
      <td>2.34</td>
      <td>Thursday</td>
      <td>2025</td>
      <td>11</td>
      <td>2025-11</td>
      <td>Top 50</td>
    </tr>
    <tr>
      <th>27697</th>
      <td>2025-11-27</td>
      <td>48</td>
      <td>Rapido (with Cris Mj)</td>
      <td>Dei V</td>
      <td>76</td>
      <td>146000</td>
      <td>album</td>
      <td>16</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b2734258ad...</td>
      <td>2.43</td>
      <td>Thursday</td>
      <td>2025</td>
      <td>11</td>
      <td>2025-11</td>
      <td>Top 50</td>
    </tr>
    <tr>
      <th>27698</th>
      <td>2025-11-27</td>
      <td>49</td>
      <td>PELIGROSA</td>
      <td>FloyyMenor</td>
      <td>83</td>
      <td>134930</td>
      <td>album</td>
      <td>7</td>
      <td>True</td>
      <td>https://i.scdn.co/image/ab67616d0000b273200e2b...</td>
      <td>2.25</td>
      <td>Thursday</td>
      <td>2025</td>
      <td>11</td>
      <td>2025-11</td>
      <td>Top 50</td>
    </tr>
    <tr>
      <th>27699</th>
      <td>2025-11-27</td>
      <td>50</td>
      <td>LUNA</td>
      <td>Feid</td>
      <td>88</td>
      <td>196800</td>
      <td>album</td>
      <td>10</td>
      <td>False</td>
      <td>https://i.scdn.co/image/ab67616d0000b273f1aad8...</td>
      <td>3.28</td>
      <td>Thursday</td>
      <td>2025</td>
      <td>11</td>
      <td>2025-11</td>
      <td>Top 50</td>
    </tr>
  </tbody>
</table>
<p>27700 rows × 16 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-e6d4a1ce-1b18-454d-ae92-6d77c99651bf')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-e6d4a1ce-1b18-454d-ae92-6d77c99651bf button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-e6d4a1ce-1b18-454d-ae92-6d77c99651bf');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_846b191f-6749-4af7-8edf-2a4ab5997a46">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('df_daily')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_846b191f-6749-4af7-8edf-2a4ab5997a46 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('df_daily');
      }
      })();
    </script>
  </div>

    </div>
  </div>




# **Phase 2 - Exploratory data analysis (EDA)**
### Exploratory data analysis on cleaned and normalized dataset
EDA divided into 6 areas:


*   Distribution of songs aacross playlist
*   Popularity of a song in the Spain's Top 50
* Song duration in Spain's Top 50
* Portion of a song which are explicit or non- explicit
* Composition of the playlist as single or as album tracks
* Change in popularity and composition month by month


# 2.1 Playlist structure and rank distribution


```python
# Count appearances of each position
position_counts = df_daily["position"].value_counts().sort_index()

position_counts.head()

```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
    <tr>
      <th>position</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>554</td>
    </tr>
    <tr>
      <th>2</th>
      <td>554</td>
    </tr>
    <tr>
      <th>3</th>
      <td>554</td>
    </tr>
    <tr>
      <th>4</th>
      <td>554</td>
    </tr>
    <tr>
      <th>5</th>
      <td>554</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
# Visualization of the position_counts

plt.figure(figsize=(12, 5))

sns.countplot(
    data=df_daily,
    x="position",
    color="steelblue"
)

plt.title("Distribution of Songs Across Playlist Positions")
plt.axis(ymin=0,ymax=1000)
plt.xlabel("Playlist Position")
plt.ylabel("Number of Observations")
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_45_0.png)
    


# 2.2 Popularity Score Analysis


```python
df_daily['popularity'].describe()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>popularity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>count</th>
      <td>27700.000000</td>
    </tr>
    <tr>
      <th>mean</th>
      <td>81.114440</td>
    </tr>
    <tr>
      <th>std</th>
      <td>10.096447</td>
    </tr>
    <tr>
      <th>min</th>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>25%</th>
      <td>76.000000</td>
    </tr>
    <tr>
      <th>50%</th>
      <td>82.000000</td>
    </tr>
    <tr>
      <th>75%</th>
      <td>87.000000</td>
    </tr>
    <tr>
      <th>max</th>
      <td>100.000000</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> float64</label>




```python
# Histogram of popularity of the songs
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df_daily,
    x="popularity",
    color='skyblue',
    bins=20,
    alpha=0.8,
    edgecolor='k',
    kde=True
)

plt.title("Histogram of Song Popularity Scores")
plt.xlabel("Popularity Score")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_48_0.png)
    


# **2.3 Song Duration Analysis**


```python
# Statistical analysis of song duration

df_daily['duration_min'].describe()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>duration_min</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>count</th>
      <td>27700.000000</td>
    </tr>
    <tr>
      <th>mean</th>
      <td>3.291080</td>
    </tr>
    <tr>
      <th>std</th>
      <td>0.723421</td>
    </tr>
    <tr>
      <th>min</th>
      <td>1.510000</td>
    </tr>
    <tr>
      <th>25%</th>
      <td>2.810000</td>
    </tr>
    <tr>
      <th>50%</th>
      <td>3.190000</td>
    </tr>
    <tr>
      <th>75%</th>
      <td>3.640000</td>
    </tr>
    <tr>
      <th>max</th>
      <td>9.250000</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> float64</label>




```python
# Histogram distribution of duration in minutes given as duration_min

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df_daily,
    x="duration_min",
    bins=25,
    kde=True
)

plt.title("Distribution of Song Duration")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_51_0.png)
    


**Observation**
- The average duration is approximately 3.29 minutes.
- The median is 3.19 minutes.
- The majority of tracks fall within the 2.81 to 3.64-minute range.
- The maximum duration is 9.25 minutes, which is unusually long compared with the central distribution.

# 2.4 Content Maturity Analysis — Explicit vs Non-Explicit


```python
# Explicit count and non-explicit count

explicit_counts = df_daily["is_explicit"].value_counts()

explicit_counts
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
    <tr>
      <th>is_explicit</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>False</th>
      <td>16086</td>
    </tr>
    <tr>
      <th>True</th>
      <td>11614</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
# explicit and non-explicit percentage

explicit_percentage = (
    df_daily["is_explicit"]
    .value_counts(normalize=True) * 100
)

explicit_percentage
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>proportion</th>
    </tr>
    <tr>
      <th>is_explicit</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>False</th>
      <td>58.072202</td>
    </tr>
    <tr>
      <th>True</th>
      <td>41.927798</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> float64</label>




```python
# Visualization of the data as exlicit and non-explicit using countplot

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df_daily,
    x="is_explicit"
)

plt.title("Explicit vs Non-Explicit Tracks")
plt.xlabel("Explicit Content")
plt.ylabel("Number of Observations")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_56_0.png)
    


**Observation**

*   Approximately 58 percent of the data are non-explicit
*   About 42 percent of the data is explicit



# 2.5 Explicit status vs popularity


```python
# Determination of explicit vs popularity characteristic

explicit_popularity = (
    df_daily.groupby("is_explicit")["popularity"]
    .agg(["count", "mean", "median", "std"])
)

explicit_popularity
```





  <div id="df-3b2d97bc-9b63-440a-b04a-667f8e28d36f" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
      <th>mean</th>
      <th>median</th>
      <th>std</th>
    </tr>
    <tr>
      <th>is_explicit</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>False</th>
      <td>16086</td>
      <td>80.158150</td>
      <td>81.0</td>
      <td>9.669624</td>
    </tr>
    <tr>
      <th>True</th>
      <td>11614</td>
      <td>82.438953</td>
      <td>83.0</td>
      <td>10.517187</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-3b2d97bc-9b63-440a-b04a-667f8e28d36f')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-3b2d97bc-9b63-440a-b04a-667f8e28d36f button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-3b2d97bc-9b63-440a-b04a-667f8e28d36f');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_73f5aa1a-8694-4d12-953a-83dd8a179f0c">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('explicit_popularity')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_73f5aa1a-8694-4d12-953a-83dd8a179f0c button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('explicit_popularity');
      }
      })();
    </script>
  </div>

    </div>
  </div>




**Observation**


*   For explicit content about 11614 data is available with mean popularity of 80.158 and median popularity of 81
*   For non-explicit content about 16086 data is available with mean popularity of 82.43 and median popularity of 83



# 2.6 Single vs Album Track Analysis


```python
# Determination of no of albums in the dataset

album_counts = df_daily["album_type"].value_counts()
album_counts
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
    </tr>
    <tr>
      <th>album_type</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>single</th>
      <td>15977</td>
    </tr>
    <tr>
      <th>album</th>
      <td>11723</td>
    </tr>
  </tbody>
</table>
</div><br><label><b>dtype:</b> int64</label>




```python
# Distribution of single and album using Countplot

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df_daily,
    x="album_type"
)

plt.title("Singles vs Album Tracks")
plt.xlabel("Release Type")
plt.ylabel("Number of Observations")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_63_0.png)
    


**Observation**
*   Singles account for approximately 57.7% of observations, compared with 42.3% for album tracks.
*   The playlist contains a substantial proportion of album tracks, so album releases should not be ignored when developing playlist strategies.







# 2.7 Explicit status by release type


```python
# Finding album tracks data with respect to explicit content

album_explicit = (
    df_daily.groupby(["album_type", "is_explicit"]).size().reset_index(name="count")
)

album_explicit
```





  <div id="df-683c6237-b06e-4026-88db-a82fac663089" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>album_type</th>
      <th>is_explicit</th>
      <th>count</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>album</td>
      <td>False</td>
      <td>5409</td>
    </tr>
    <tr>
      <th>1</th>
      <td>album</td>
      <td>True</td>
      <td>6314</td>
    </tr>
    <tr>
      <th>2</th>
      <td>single</td>
      <td>False</td>
      <td>10677</td>
    </tr>
    <tr>
      <th>3</th>
      <td>single</td>
      <td>True</td>
      <td>5300</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-683c6237-b06e-4026-88db-a82fac663089')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-683c6237-b06e-4026-88db-a82fac663089 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-683c6237-b06e-4026-88db-a82fac663089');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_7dc9a47c-1f86-41d5-bcab-248137bc43f6">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('album_explicit')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_7dc9a47c-1f86-41d5-bcab-248137bc43f6 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('album_explicit');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
pd.crosstab(
    df_daily["album_type"],
    df_daily["is_explicit"],
    normalize="index"
) * 100
```





  <div id="df-1567cdea-b431-46d2-a922-795e7ae113c1" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th>is_explicit</th>
      <th>False</th>
      <th>True</th>
    </tr>
    <tr>
      <th>album_type</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>album</th>
      <td>46.140067</td>
      <td>53.859933</td>
    </tr>
    <tr>
      <th>single</th>
      <td>66.827314</td>
      <td>33.172686</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-1567cdea-b431-46d2-a922-795e7ae113c1')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-1567cdea-b431-46d2-a922-795e7ae113c1 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-1567cdea-b431-46d2-a922-795e7ae113c1');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>




**Observation**
* There are about 46 percent album tracks which are non-explicit and 54 percent which are explicit
* And about 67 percent single track which are non-explicit and 33 percent of single tracks which are explicit  

# 2.8 Popularity vs Playlist Position


```python
# Correlation between popularity and position

correlation = df_daily[
    ["popularity", "position"]
].corr()

correlation
```





  <div id="df-6c48ef83-4643-4fc7-9b76-74b533c90e9a" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>popularity</th>
      <th>position</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>popularity</th>
      <td>1.000000</td>
      <td>-0.200127</td>
    </tr>
    <tr>
      <th>position</th>
      <td>-0.200127</td>
      <td>1.000000</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-6c48ef83-4643-4fc7-9b76-74b533c90e9a')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-6c48ef83-4643-4fc7-9b76-74b533c90e9a button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-6c48ef83-4643-4fc7-9b76-74b533c90e9a');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_c0622055-d3be-446a-8b13-59213eeaef47">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('correlation')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_c0622055-d3be-446a-8b13-59213eeaef47 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('correlation');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# heatmap of the popularity and position

plt.figure(figsize=(6, 4))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.show()

```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_71_0.png)
    



```python
# Other plots

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df_daily,
    x="position",
    y="popularity",
    alpha=0.25
)

plt.title("Popularity Score vs Playlist Position")
plt.xlabel("Playlist Position (1 = Best)")
plt.ylabel("Popularity Score")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_72_0.png)
    



```python
# Dividing position in 5 category with respect to popularity
df_daily["rank_position"] = pd.cut(
    df_daily["position"],
    bins=[0, 10, 20, 30, 40, 50],
    labels=[
        "Top 10",
        "Top 20",
        "Top 30",
        "Top 40",
        "Top 50"
    ]
)

# Finding mean and median for popularity vs position
rank_popularity = (
    df_daily.groupby("rank_position", observed=True)["popularity"]
    .agg(["mean", "median"])
)

rank_popularity
```





  <div id="df-11a22d0e-764e-438c-8517-9ba09b775ec4" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>mean</th>
      <th>median</th>
    </tr>
    <tr>
      <th>rank_position</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Top 10</th>
      <td>84.687726</td>
      <td>85.0</td>
    </tr>
    <tr>
      <th>Top 20</th>
      <td>82.003430</td>
      <td>83.0</td>
    </tr>
    <tr>
      <th>Top 30</th>
      <td>80.014801</td>
      <td>81.0</td>
    </tr>
    <tr>
      <th>Top 40</th>
      <td>80.129603</td>
      <td>81.0</td>
    </tr>
    <tr>
      <th>Top 50</th>
      <td>78.736643</td>
      <td>79.0</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-11a22d0e-764e-438c-8517-9ba09b775ec4')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-11a22d0e-764e-438c-8517-9ba09b775ec4 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-11a22d0e-764e-438c-8517-9ba09b775ec4');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_792ddd6b-9f48-4a85-bdf2-7816724c399d">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('rank_popularity')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_792ddd6b-9f48-4a85-bdf2-7816724c399d button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('rank_popularity');
      }
      })();
    </script>
  </div>

    </div>
  </div>




**Observation**
  
  Top 10 songs have the highest average popularity score (84.69), while the bottom 10 songs have the lowest average (78.74). This supports a weak association between popularity and playlist position, but popularity alone does not explain rank.

# 2.9 Song Duration vs Playlist Position


```python
# Correlation between duration and playlist position.

duration_position_corr = df_daily[
    ["duration_min", "position"]
].corr()

duration_position_corr
```





  <div id="df-665bcdf7-2efa-4363-b342-7090425acdf2" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>duration_min</th>
      <th>position</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>duration_min</th>
      <td>1.000000</td>
      <td>-0.008786</td>
    </tr>
    <tr>
      <th>position</th>
      <td>-0.008786</td>
      <td>1.000000</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-665bcdf7-2efa-4363-b342-7090425acdf2')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-665bcdf7-2efa-4363-b342-7090425acdf2 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-665bcdf7-2efa-4363-b342-7090425acdf2');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_93a5c7ce-1bd0-4eab-bb8f-3dbfc3fda8a7">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('duration_position_corr')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_93a5c7ce-1bd0-4eab-bb8f-3dbfc3fda8a7 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('duration_position_corr');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# Heatmap between duration and playlist position.

plt.figure(figsize=(6, 4))

sns.heatmap(
    duration_position_corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_77_0.png)
    


**Observation**

   There is no meaningful linear relationship between song duration and playlist position in this dataset.

# 2.10 Monthly Popularity Trend Analysis


```python
# Change of average song popularity over time in Spain's Top 50 by month

monthly_popularity = (
    df_daily.groupby("year_month")["popularity"]
    .mean()
    .reset_index()
)

monthly_popularity


```





  <div id="df-66539c6e-988f-4e22-9d81-f1c2ced643b4" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>year_month</th>
      <th>popularity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2024-05</td>
      <td>85.362857</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2024-06</td>
      <td>86.428000</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2024-07</td>
      <td>87.603871</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2024-08</td>
      <td>84.535484</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2024-09</td>
      <td>82.805333</td>
    </tr>
    <tr>
      <th>5</th>
      <td>2024-10</td>
      <td>81.459355</td>
    </tr>
    <tr>
      <th>6</th>
      <td>2024-11</td>
      <td>82.609333</td>
    </tr>
    <tr>
      <th>7</th>
      <td>2024-12</td>
      <td>81.454839</td>
    </tr>
    <tr>
      <th>8</th>
      <td>2025-01</td>
      <td>82.382581</td>
    </tr>
    <tr>
      <th>9</th>
      <td>2025-02</td>
      <td>83.139286</td>
    </tr>
    <tr>
      <th>10</th>
      <td>2025-03</td>
      <td>82.041429</td>
    </tr>
    <tr>
      <th>11</th>
      <td>2025-04</td>
      <td>80.250667</td>
    </tr>
    <tr>
      <th>12</th>
      <td>2025-05</td>
      <td>79.641935</td>
    </tr>
    <tr>
      <th>13</th>
      <td>2025-06</td>
      <td>74.817333</td>
    </tr>
    <tr>
      <th>14</th>
      <td>2025-07</td>
      <td>78.359333</td>
    </tr>
    <tr>
      <th>15</th>
      <td>2025-08</td>
      <td>77.791333</td>
    </tr>
    <tr>
      <th>16</th>
      <td>2025-09</td>
      <td>79.142667</td>
    </tr>
    <tr>
      <th>17</th>
      <td>2025-10</td>
      <td>77.341935</td>
    </tr>
    <tr>
      <th>18</th>
      <td>2025-11</td>
      <td>75.708148</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-66539c6e-988f-4e22-9d81-f1c2ced643b4')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-66539c6e-988f-4e22-9d81-f1c2ced643b4 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-66539c6e-988f-4e22-9d81-f1c2ced643b4');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_6bbe4fe0-c456-481d-8ac0-ae02b77a7755">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('monthly_popularity')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_6bbe4fe0-c456-481d-8ac0-ae02b77a7755 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('monthly_popularity');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# Visualization of the data obtained

plt.figure(figsize=(14, 6))

monthly_popularity.plot(
    marker="o",
    linewidth=2
)

plt.title("Monthly Average Popularity Score")
plt.xlabel("Month")
plt.ylabel("Average Popularity")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()
```


    <Figure size 1400x600 with 0 Axes>



    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_81_1.png)
    


**Observation**
- The highest monthly average in this period occurred in July 2024: 87.60.
- The lowest monthly average occurred in June 2025: 74.82.
- Average popularity generally declined from the first half of the dataset toward the latter part, although there were some recoveries.

# 2.11 Monthly Playlist Composition


```python
# Change of the composition of the playlist over time

monthly_mix = (
    df_daily.groupby("year_month")
    .agg(
        explicit_share=("is_explicit", "mean"),
        single_share=(
            "album_type",
            lambda x: (x == "single").mean()
        )
    )
)

monthly_mix["explicit_share"] *= 100
monthly_mix["single_share"] *= 100

monthly_mix
```





  <div id="df-18df9cc7-a905-4b68-8933-98099d5ae647" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>explicit_share</th>
      <th>single_share</th>
    </tr>
    <tr>
      <th>year_month</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>2024-05</th>
      <td>30.142857</td>
      <td>60.142857</td>
    </tr>
    <tr>
      <th>2024-06</th>
      <td>37.466667</td>
      <td>64.066667</td>
    </tr>
    <tr>
      <th>2024-07</th>
      <td>39.161290</td>
      <td>63.741935</td>
    </tr>
    <tr>
      <th>2024-08</th>
      <td>41.225806</td>
      <td>65.483871</td>
    </tr>
    <tr>
      <th>2024-09</th>
      <td>38.733333</td>
      <td>63.266667</td>
    </tr>
    <tr>
      <th>2024-10</th>
      <td>49.935484</td>
      <td>54.064516</td>
    </tr>
    <tr>
      <th>2024-11</th>
      <td>44.533333</td>
      <td>51.600000</td>
    </tr>
    <tr>
      <th>2024-12</th>
      <td>36.709677</td>
      <td>48.193548</td>
    </tr>
    <tr>
      <th>2025-01</th>
      <td>38.709677</td>
      <td>49.354839</td>
    </tr>
    <tr>
      <th>2025-02</th>
      <td>40.642857</td>
      <td>59.642857</td>
    </tr>
    <tr>
      <th>2025-03</th>
      <td>44.428571</td>
      <td>63.357143</td>
    </tr>
    <tr>
      <th>2025-04</th>
      <td>40.933333</td>
      <td>60.733333</td>
    </tr>
    <tr>
      <th>2025-05</th>
      <td>44.193548</td>
      <td>57.612903</td>
    </tr>
    <tr>
      <th>2025-06</th>
      <td>43.200000</td>
      <td>53.733333</td>
    </tr>
    <tr>
      <th>2025-07</th>
      <td>44.333333</td>
      <td>62.400000</td>
    </tr>
    <tr>
      <th>2025-08</th>
      <td>43.933333</td>
      <td>56.600000</td>
    </tr>
    <tr>
      <th>2025-09</th>
      <td>45.466667</td>
      <td>56.466667</td>
    </tr>
    <tr>
      <th>2025-10</th>
      <td>42.580645</td>
      <td>58.838710</td>
    </tr>
    <tr>
      <th>2025-11</th>
      <td>44.370370</td>
      <td>47.629630</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-18df9cc7-a905-4b68-8933-98099d5ae647')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-18df9cc7-a905-4b68-8933-98099d5ae647 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-18df9cc7-a905-4b68-8933-98099d5ae647');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_f04f3948-197c-486f-a52e-a60f9ee8d89f">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('monthly_mix')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_f04f3948-197c-486f-a52e-a60f9ee8d89f button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('monthly_mix');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# Ploting the extracted data of explicit and single shares with respect to month

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_mix.index.astype(str),
    monthly_mix["explicit_share"],
    marker="o",
    label="Explicit content"
)

plt.plot(
    monthly_mix.index.astype(str),
    monthly_mix["single_share"],
    marker="o",
    label="Singles"
)

plt.title("Monthly Playlist Composition")
plt.xlabel("Month")
plt.ylabel("Percentage of Playlist Observations")

plt.legend()
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_85_0.png)
    


**Observation**
- The monthly share of explicit observations fluctuates, reaching 50% in October 2024, then generally staying in the low-to-mid 40% range through much of 2025.
- The single share also fluctuates. It reaches 64% to 65% during some mid-2024 months, falls below 50% in December 2024, and is again below 50% in November 2025.
- This suggests that playlist composition changes over time. However, monthly changes could be influenced by the lifecycle of individual songs, seasonal releases, genre changes, and other factors.

# 2.12 Artist Representation — Exploratory Analysis


```python
# Appearence of an artist credits most frequently in the daily playlist observations

artist_analysis = (
    df_daily.groupby("artist")
    .agg(
        playlist_observations=("song", "size"),
        unique_tracks=("song", "nunique"),
        average_popularity=("popularity", "mean"),
        average_position=("position", "mean")
    )
    .sort_values(
        "playlist_observations",
        ascending=False
    )
)

artist_analysis.head(15)
```





  <div id="df-c4f27c0b-729c-4849-bddc-398b204c2785" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>playlist_observations</th>
      <th>unique_tracks</th>
      <th>average_popularity</th>
      <th>average_position</th>
    </tr>
    <tr>
      <th>artist</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Myke Towers</th>
      <td>1226</td>
      <td>24</td>
      <td>81.911093</td>
      <td>20.327080</td>
    </tr>
    <tr>
      <th>Quevedo</th>
      <td>1102</td>
      <td>24</td>
      <td>84.888385</td>
      <td>24.676044</td>
    </tr>
    <tr>
      <th>KAROL G</th>
      <td>921</td>
      <td>9</td>
      <td>88.763301</td>
      <td>26.221498</td>
    </tr>
    <tr>
      <th>Bad Bunny</th>
      <td>819</td>
      <td>22</td>
      <td>88.506716</td>
      <td>20.681319</td>
    </tr>
    <tr>
      <th>Mora</th>
      <td>812</td>
      <td>19</td>
      <td>81.657635</td>
      <td>24.264778</td>
    </tr>
    <tr>
      <th>Dei V</th>
      <td>652</td>
      <td>6</td>
      <td>75.674847</td>
      <td>25.466258</td>
    </tr>
    <tr>
      <th>Saiko</th>
      <td>650</td>
      <td>9</td>
      <td>77.813846</td>
      <td>25.156923</td>
    </tr>
    <tr>
      <th>Feid</th>
      <td>641</td>
      <td>18</td>
      <td>83.806552</td>
      <td>21.797192</td>
    </tr>
    <tr>
      <th>SAIKO</th>
      <td>583</td>
      <td>16</td>
      <td>74.101201</td>
      <td>24.749571</td>
    </tr>
    <tr>
      <th>Rauw Alejandro</th>
      <td>565</td>
      <td>19</td>
      <td>80.451327</td>
      <td>22.451327</td>
    </tr>
    <tr>
      <th>Manuel Turizo</th>
      <td>541</td>
      <td>2</td>
      <td>85.362292</td>
      <td>26.841035</td>
    </tr>
    <tr>
      <th>Lola Indigo</th>
      <td>463</td>
      <td>5</td>
      <td>76.580994</td>
      <td>21.494600</td>
    </tr>
    <tr>
      <th>Eladio Carrion</th>
      <td>392</td>
      <td>19</td>
      <td>84.456633</td>
      <td>31.436224</td>
    </tr>
    <tr>
      <th>Sebastian Yatra &amp; Manuel Turizo &amp; Beéle</th>
      <td>384</td>
      <td>1</td>
      <td>85.260417</td>
      <td>29.015625</td>
    </tr>
    <tr>
      <th>DELLAFUENTE &amp; Morad</th>
      <td>329</td>
      <td>2</td>
      <td>77.422492</td>
      <td>23.723404</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-c4f27c0b-729c-4849-bddc-398b204c2785')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-c4f27c0b-729c-4849-bddc-398b204c2785 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-c4f27c0b-729c-4849-bddc-398b204c2785');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>




**Observation**
- Myke Towers and Quevedo have the highest number of playlist observations under their exact artist-credit strings.

- This is an observation-based count, not necessarily a measure of individual artist market share. Artist credits can include collaborations, and artist names may have inconsistent capitalization (for example, Saiko and SAIKO).
- We need to normalize artist identities before doing definitive artist-level analysis.

# **Phase 3 — Song Lifecycle Construction**
  
   In this section we transform the data into a lifecycle table where each song has its own history.
   
   We will seek about the questions that are related to each song history, popularity, ranking in the playlist, peak ranking, maturity and other characteristics

   Typical related questions we will seek answers for are that:
   - How long did each song remain in the playlist?
   - When did it enter?
   - What was its best position?
   - Did it leave and return?
   - How quickly did it peak?

# 3.1 Data prepareation for lifecyle calculation


```python
# Loading raw original data
raw = pd.read_csv("/content/Atlantic_Spain.csv")

# Convert date
raw["date"] = pd.to_datetime(
    raw["date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Remove exact duplicates
df = raw.drop_duplicates().copy()

# Exclude abnormal snapshot
df = df[df["date"] != pd.Timestamp("2025-03-01")]

# Sort records
df = df.sort_values(
    ["date", "position"]
).copy()
```


```python
# Song and artist name normalization

for col in ["song", "artist"]:

    df[col + "_norm"] = (
        df[col]
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
    )
```


```python
# Create song identity key

df["song_key"] = (
    df["song_norm"] + " | " + df["artist_norm"]
)
```


```python
# Sequrntial index for valid playlist index

snapshot_dates = sorted(df["date"].unique())

snapshot_index = {
    pd.Timestamp(date): index
    for index, date in enumerate(snapshot_dates)
}

df["snapshot_idx"] = df["date"].map(snapshot_index)
```

# 3.2 Calculating song lifecycle metrics


```python
df['song_key'].nunique()


```




    575




```python
# Lifecycle construction
lifecycle_rows = []
episode_rows = []

for song_key, g in df.groupby("song_key", sort=False):

    g = g.sort_values("date")

    # Dates on which this song was present
    observed_dates = (
        g["date"]
        .drop_duplicates()
        .sort_values()
    )

    # Convert dates to valid snapshot sequence numbers
    idx = observed_dates.map(snapshot_index).to_numpy()

    # New episode starts if song returns after
    # being absent from at least one valid snapshot
    starts = np.r_[True, np.diff(idx) > 1]

    start_positions = np.where(starts)[0]

    # Entry and last appearance
    entry_date = g["date"].min()
    last_date = g["date"].max()

    # Peak rank
    peak_position = g["position"].min()

    peak_date = g.loc[
        g["position"].eq(peak_position),
        "date"
    ].min()

    # Entry and last recorded rank
    entry_position = g.loc[
        g["date"].eq(entry_date),
        "position"
    ].min()

    last_position = g.loc[
        g["date"].eq(last_date),
        "position"
    ].min()

    # Is this song present in the final snapshot?
    current = (
        last_date == pd.Timestamp(snapshot_dates[-1])
    )

    # Last seven valid playlist snapshots
    recent = g[
        g["snapshot_idx"] >=
        max(0, len(snapshot_dates) - 7)
    ]

    # Last seven song appearances
    tail = g.tail(7)

    # Rank trend based on last seven song observations
    slope = (
        np.polyfit(
            tail["snapshot_idx"],
            tail["position"],
            1
        )[0]
        if len(tail) >= 2
        else np.nan
    )

    top10_recent = int(
        recent["position"].le(10).sum()
    )

    # Calendar span
    calendar_span = (
        (last_date - entry_date).days + 1
    )

    # Lifecycle stage
    if not current:
        stage = "Exited"

    elif calendar_span <= 7:
        stage = "New Entry"

    elif top10_recent >= 5:
        stage = "Peak Phase"

    elif len(tail) >= 3 and slope <= -0.5:
        stage = "Growth Phase"

    elif len(tail) >= 3 and slope >= 0.5:
        stage = "Decline Phase"

    else:
        stage = "Mature Phase"

    # Store lifecycle metrics
    lifecycle_rows.append({

        "song_key": song_key,
        "song": g["song"].iloc[0],
        "artist": g["artist"].iloc[0],

        "entry_date": entry_date,
        "last_seen_date": last_date,

        "entry_position": int(entry_position),
        "last_position": int(last_position),

        "observed_days": len(observed_dates),

        "calendar_span_days_inclusive":
            calendar_span,

        "days_between_entry_and_last":
            (last_date - entry_date).days,

        "peak_position": int(peak_position),
        "peak_date": peak_date,

        "days_to_peak":
            (peak_date - entry_date).days,

        "average_position":
            g["position"].mean(),

        "median_position":
            g["position"].median(),

        "worst_position":
            int(g["position"].max()),

        "top10_observed_days":
            int(g["position"].le(10).sum()),

        "top10_share":
            g["position"].le(10).mean(),

        "episode_count":
            int(starts.sum()),

        "reentry_count":
            int(starts.sum() - 1),

        "last7_rank_slope": slope,

        "lifecycle_stage": stage,

        "currently_on_playlist": current,

        "popularity_first":
            g.loc[
                g["date"].eq(entry_date),
                "popularity"
            ].mean(),

        "popularity_last":
            g.loc[
                g["date"].eq(last_date),
                "popularity"
            ].mean(),

        "popularity_peak":
            g["popularity"].max()
    })

# Create final song-level table
life1 = pd.DataFrame(lifecycle_rows)
pd.set_option("display.max_columns",None)
life1
```





  <div id="df-c04b069f-cfb3-4ca5-90f3-a3dfb6998a4f" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_key</th>
      <th>song</th>
      <th>artist</th>
      <th>entry_date</th>
      <th>last_seen_date</th>
      <th>entry_position</th>
      <th>last_position</th>
      <th>observed_days</th>
      <th>calendar_span_days_inclusive</th>
      <th>days_between_entry_and_last</th>
      <th>peak_position</th>
      <th>peak_date</th>
      <th>days_to_peak</th>
      <th>average_position</th>
      <th>median_position</th>
      <th>worst_position</th>
      <th>top10_observed_days</th>
      <th>top10_share</th>
      <th>episode_count</th>
      <th>reentry_count</th>
      <th>last7_rank_slope</th>
      <th>lifecycle_stage</th>
      <th>currently_on_playlist</th>
      <th>popularity_first</th>
      <th>popularity_last</th>
      <th>popularity_peak</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>2024-05-18</td>
      <td>2025-05-03</td>
      <td>1</td>
      <td>45</td>
      <td>207</td>
      <td>351</td>
      <td>350</td>
      <td>1</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.101449</td>
      <td>17.0</td>
      <td>50</td>
      <td>38</td>
      <td>0.183575</td>
      <td>8</td>
      <td>7</td>
      <td>-0.043467</td>
      <td>Exited</td>
      <td>False</td>
      <td>84.0</td>
      <td>63.0</td>
      <td>85</td>
    </tr>
    <tr>
      <th>1</th>
      <td>el tonto | lola indigo</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>2024-05-18</td>
      <td>2025-01-10</td>
      <td>2</td>
      <td>50</td>
      <td>205</td>
      <td>238</td>
      <td>237</td>
      <td>2</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.965854</td>
      <td>19.0</td>
      <td>50</td>
      <td>37</td>
      <td>0.180488</td>
      <td>5</td>
      <td>4</td>
      <td>0.535714</td>
      <td>Exited</td>
      <td>False</td>
      <td>83.0</td>
      <td>75.0</td>
      <td>84</td>
    </tr>
    <tr>
      <th>2</th>
      <td>acróstico | shakira</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>2024-05-18</td>
      <td>2024-07-09</td>
      <td>3</td>
      <td>50</td>
      <td>53</td>
      <td>53</td>
      <td>52</td>
      <td>1</td>
      <td>2024-05-19</td>
      <td>1</td>
      <td>18.339623</td>
      <td>18.0</td>
      <td>50</td>
      <td>21</td>
      <td>0.396226</td>
      <td>1</td>
      <td>0</td>
      <td>0.714286</td>
      <td>Exited</td>
      <td>False</td>
      <td>81.0</td>
      <td>92.0</td>
      <td>92</td>
    </tr>
    <tr>
      <th>3</th>
      <td>beso | rosalía &amp; rauw alejandro</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>2024-05-18</td>
      <td>2024-10-06</td>
      <td>4</td>
      <td>47</td>
      <td>142</td>
      <td>142</td>
      <td>141</td>
      <td>4</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>21.929577</td>
      <td>20.0</td>
      <td>49</td>
      <td>19</td>
      <td>0.133803</td>
      <td>1</td>
      <td>0</td>
      <td>-0.392857</td>
      <td>Exited</td>
      <td>False</td>
      <td>96.0</td>
      <td>89.0</td>
      <td>96</td>
    </tr>
    <tr>
      <th>4</th>
      <td>el merengue | marshmello &amp; manuel turizo</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>2024-05-18</td>
      <td>2024-11-03</td>
      <td>5</td>
      <td>21</td>
      <td>170</td>
      <td>170</td>
      <td>169</td>
      <td>5</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>13.005882</td>
      <td>10.0</td>
      <td>40</td>
      <td>87</td>
      <td>0.511765</td>
      <td>1</td>
      <td>0</td>
      <td>-0.821429</td>
      <td>Exited</td>
      <td>False</td>
      <td>91.0</td>
      <td>89.0</td>
      <td>92</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>570</th>
      <td>que asco de todo | quevedo</td>
      <td>QUE ASCO DE TODO</td>
      <td>Quevedo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>19</td>
      <td>35</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>19</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>28.750000</td>
      <td>30.5</td>
      <td>35</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>4.900000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>61.0</td>
      <td>66.0</td>
      <td>66</td>
    </tr>
    <tr>
      <th>571</th>
      <td>qué pecao | manuel turizo</td>
      <td>Qué Pecao</td>
      <td>Manuel Turizo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>34</td>
      <td>44</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>34</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>39.000000</td>
      <td>39.0</td>
      <td>44</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>42.0</td>
      <td>55.0</td>
      <td>55</td>
    </tr>
    <tr>
      <th>572</th>
      <td>2am | sebastian yatra &amp; bad gyal</td>
      <td>2AM</td>
      <td>Sebastian Yatra &amp; Bad Gyal</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>41</td>
      <td>31</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>31</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>39.500000</td>
      <td>40.0</td>
      <td>47</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>-3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>55.0</td>
      <td>64.0</td>
      <td>64</td>
    </tr>
    <tr>
      <th>573</th>
      <td>cosas pendientes | maluma</td>
      <td>Cosas Pendientes</td>
      <td>Maluma</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>48</td>
      <td>37</td>
      <td>2</td>
      <td>4</td>
      <td>3</td>
      <td>37</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>42.500000</td>
      <td>42.5</td>
      <td>48</td>
      <td>0</td>
      <td>0.000000</td>
      <td>2</td>
      <td>1</td>
      <td>-3.666667</td>
      <td>New Entry</td>
      <td>True</td>
      <td>64.0</td>
      <td>73.0</td>
      <td>73</td>
    </tr>
    <tr>
      <th>574</th>
      <td>ma meilleure ennemie (from the series arcane l...</td>
      <td>Ma Meilleure Ennemie (from the series Arcane L...</td>
      <td>Stromae &amp; Pomme &amp; Arcane</td>
      <td>2025-11-27</td>
      <td>2025-11-27</td>
      <td>38</td>
      <td>38</td>
      <td>1</td>
      <td>1</td>
      <td>0</td>
      <td>38</td>
      <td>2025-11-27</td>
      <td>0</td>
      <td>38.000000</td>
      <td>38.0</td>
      <td>38</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>NaN</td>
      <td>New Entry</td>
      <td>True</td>
      <td>77.0</td>
      <td>77.0</td>
      <td>77</td>
    </tr>
  </tbody>
</table>
<p>575 rows × 26 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-c04b069f-cfb3-4ca5-90f3-a3dfb6998a4f')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-c04b069f-cfb3-4ca5-90f3-a3dfb6998a4f button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-c04b069f-cfb3-4ca5-90f3-a3dfb6998a4f');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_125fb085-c1ff-45fe-9d47-3752d0144142">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('life1')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_125fb085-c1ff-45fe-9d47-3752d0144142 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('life1');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# from google.colab import files
# life1.to_csv('life1.csv')
# files.download('life1.csv')
```

**Observation**

- The loop creates a separate dictionary of metrics for every song. At the end, pd.DataFrame(lifecycle_rows) turns these dictionaries into a table.
- The result life is our song lifecycle dataset.


# 3.3 Identification of playlist re-entries and episodes of each song


```python
# Finding episode data matrics related to each song
episode_rows = []

for song_key, g in df.groupby("song_key", sort=False):

    g = g.sort_values("date")

    observed_dates = (
        g["date"]
        .drop_duplicates()
        .sort_values()
    )

    idx = observed_dates.map(snapshot_index).to_numpy()

    starts = np.r_[True, np.diff(idx) > 1]

    start_positions = np.where(starts)[0]

    for episode_no, start_idx in enumerate(
        start_positions,
        start=1
    ):

        if episode_no < len(start_positions) + 1:

            end_idx = (
                start_positions[episode_no] - 1
                if episode_no < len(start_positions)
                else len(observed_dates) - 1
            )

        episode_dates = observed_dates.iloc[
            start_idx:end_idx + 1
        ]

        ep_start = episode_dates.iloc[0]
        ep_end = episode_dates.iloc[-1]

        ep_rows = g[g["date"].isin(episode_dates)]

        episode_rows.append({

            "song_key": song_key,
            "song": g["song"].iloc[0],
            "artist": g["artist"].iloc[0],

            "episode_number": episode_no,

            "episode_entry": ep_start,
            "episode_last_seen": ep_end,

            "observed_days_in_episode":
                len(episode_dates),

            "calendar_span_days_inclusive":
                (ep_end - ep_start).days + 1,

            "episode_peak_position":
                int(ep_rows["position"].min())
        })

episodes = pd.DataFrame(episode_rows)

episodes
```





  <div id="df-83129452-1142-4a23-9a35-e008e9c35e3c" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_key</th>
      <th>song</th>
      <th>artist</th>
      <th>episode_number</th>
      <th>episode_entry</th>
      <th>episode_last_seen</th>
      <th>observed_days_in_episode</th>
      <th>calendar_span_days_inclusive</th>
      <th>episode_peak_position</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>1</td>
      <td>2024-05-18</td>
      <td>2024-10-13</td>
      <td>149</td>
      <td>149</td>
      <td>1</td>
    </tr>
    <tr>
      <th>1</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>2</td>
      <td>2024-10-19</td>
      <td>2024-10-20</td>
      <td>2</td>
      <td>2</td>
      <td>49</td>
    </tr>
    <tr>
      <th>2</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>3</td>
      <td>2024-10-23</td>
      <td>2024-10-23</td>
      <td>1</td>
      <td>1</td>
      <td>49</td>
    </tr>
    <tr>
      <th>3</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>4</td>
      <td>2024-10-26</td>
      <td>2024-11-07</td>
      <td>13</td>
      <td>13</td>
      <td>42</td>
    </tr>
    <tr>
      <th>4</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>5</td>
      <td>2024-11-09</td>
      <td>2024-11-10</td>
      <td>2</td>
      <td>2</td>
      <td>50</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>998</th>
      <td>qué pecao | manuel turizo</td>
      <td>Qué Pecao</td>
      <td>Manuel Turizo</td>
      <td>1</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>4</td>
      <td>4</td>
      <td>34</td>
    </tr>
    <tr>
      <th>999</th>
      <td>2am | sebastian yatra &amp; bad gyal</td>
      <td>2AM</td>
      <td>Sebastian Yatra &amp; Bad Gyal</td>
      <td>1</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>4</td>
      <td>4</td>
      <td>31</td>
    </tr>
    <tr>
      <th>1000</th>
      <td>cosas pendientes | maluma</td>
      <td>Cosas Pendientes</td>
      <td>Maluma</td>
      <td>1</td>
      <td>2025-11-24</td>
      <td>2025-11-24</td>
      <td>1</td>
      <td>1</td>
      <td>48</td>
    </tr>
    <tr>
      <th>1001</th>
      <td>cosas pendientes | maluma</td>
      <td>Cosas Pendientes</td>
      <td>Maluma</td>
      <td>2</td>
      <td>2025-11-27</td>
      <td>2025-11-27</td>
      <td>1</td>
      <td>1</td>
      <td>37</td>
    </tr>
    <tr>
      <th>1002</th>
      <td>ma meilleure ennemie (from the series arcane l...</td>
      <td>Ma Meilleure Ennemie (from the series Arcane L...</td>
      <td>Stromae &amp; Pomme &amp; Arcane</td>
      <td>1</td>
      <td>2025-11-27</td>
      <td>2025-11-27</td>
      <td>1</td>
      <td>1</td>
      <td>38</td>
    </tr>
  </tbody>
</table>
<p>1003 rows × 9 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-83129452-1142-4a23-9a35-e008e9c35e3c')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-83129452-1142-4a23-9a35-e008e9c35e3c button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-83129452-1142-4a23-9a35-e008e9c35e3c');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_d525bdb3-a1bd-4abd-acd9-22ae7651f1b4">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('episodes')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_d525bdb3-a1bd-4abd-acd9-22ae7651f1b4 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('episodes');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# from google.colab import files
# episodes.to_csv('episodes.csv')
# files.download('episodes.csv')
```

# 3.4 Attach release attributes to the lifecycle table


```python
# mode for categorical fields and the median for duration.
import numpy as np

# Function to handle empty mode results
def safe_mode(s):
    m = s.mode()
    return m.iloc[0] if not m.empty else np.nan


# Aggregate song attributes
attributes = df.groupby("song_key").agg(

    album_type=(
        "album_type",
        safe_mode
    ),

    is_explicit=(
        "is_explicit",
        safe_mode
    ),

    duration_ms=(
        "duration_ms",
        "median"
    ),

    total_tracks=(
        "total_tracks",
        safe_mode
    ),

    album_type_conflict=(
        "album_type",
        lambda s: s.nunique() > 1
    ),

    explicit_conflict=(
        "is_explicit",
        lambda s: s.nunique() > 1
    )

).reset_index()


# Merge with lifecycle data
life1 = life1.merge(
    attributes,
    on="song_key",
    how="left"
)


# Convert duration from milliseconds to minutes
life1["duration_min"] = (
    life1["duration_ms"] / 60000
)

# Display results
life1.head()


life1
```





  <div id="df-e5d5e366-0e8f-489d-be80-2cc9234b88ec" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_key</th>
      <th>song</th>
      <th>artist</th>
      <th>entry_date</th>
      <th>last_seen_date</th>
      <th>entry_position</th>
      <th>last_position</th>
      <th>observed_days</th>
      <th>calendar_span_days_inclusive</th>
      <th>days_between_entry_and_last</th>
      <th>peak_position</th>
      <th>peak_date</th>
      <th>days_to_peak</th>
      <th>average_position</th>
      <th>median_position</th>
      <th>worst_position</th>
      <th>top10_observed_days</th>
      <th>top10_share</th>
      <th>episode_count</th>
      <th>reentry_count</th>
      <th>last7_rank_slope</th>
      <th>lifecycle_stage</th>
      <th>currently_on_playlist</th>
      <th>popularity_first</th>
      <th>popularity_last</th>
      <th>popularity_peak</th>
      <th>album_type</th>
      <th>is_explicit</th>
      <th>duration_ms</th>
      <th>total_tracks</th>
      <th>album_type_conflict</th>
      <th>explicit_conflict</th>
      <th>duration_min</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>2024-05-18</td>
      <td>2025-05-03</td>
      <td>1</td>
      <td>45</td>
      <td>207</td>
      <td>351</td>
      <td>350</td>
      <td>1</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.101449</td>
      <td>17.0</td>
      <td>50</td>
      <td>38</td>
      <td>0.183575</td>
      <td>8</td>
      <td>7</td>
      <td>-0.043467</td>
      <td>Exited</td>
      <td>False</td>
      <td>84.0</td>
      <td>63.0</td>
      <td>85</td>
      <td>single</td>
      <td>False</td>
      <td>190909.0</td>
      <td>1</td>
      <td>True</td>
      <td>False</td>
      <td>3.181817</td>
    </tr>
    <tr>
      <th>1</th>
      <td>el tonto | lola indigo</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>2024-05-18</td>
      <td>2025-01-10</td>
      <td>2</td>
      <td>50</td>
      <td>205</td>
      <td>238</td>
      <td>237</td>
      <td>2</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.965854</td>
      <td>19.0</td>
      <td>50</td>
      <td>37</td>
      <td>0.180488</td>
      <td>5</td>
      <td>4</td>
      <td>0.535714</td>
      <td>Exited</td>
      <td>False</td>
      <td>83.0</td>
      <td>75.0</td>
      <td>84</td>
      <td>album</td>
      <td>False</td>
      <td>187986.0</td>
      <td>11</td>
      <td>False</td>
      <td>False</td>
      <td>3.133100</td>
    </tr>
    <tr>
      <th>2</th>
      <td>acróstico | shakira</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>2024-05-18</td>
      <td>2024-07-09</td>
      <td>3</td>
      <td>50</td>
      <td>53</td>
      <td>53</td>
      <td>52</td>
      <td>1</td>
      <td>2024-05-19</td>
      <td>1</td>
      <td>18.339623</td>
      <td>18.0</td>
      <td>50</td>
      <td>21</td>
      <td>0.396226</td>
      <td>1</td>
      <td>0</td>
      <td>0.714286</td>
      <td>Exited</td>
      <td>False</td>
      <td>81.0</td>
      <td>92.0</td>
      <td>92</td>
      <td>single</td>
      <td>False</td>
      <td>170785.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>2.846417</td>
    </tr>
    <tr>
      <th>3</th>
      <td>beso | rosalía &amp; rauw alejandro</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>2024-05-18</td>
      <td>2024-10-06</td>
      <td>4</td>
      <td>47</td>
      <td>142</td>
      <td>142</td>
      <td>141</td>
      <td>4</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>21.929577</td>
      <td>20.0</td>
      <td>49</td>
      <td>19</td>
      <td>0.133803</td>
      <td>1</td>
      <td>0</td>
      <td>-0.392857</td>
      <td>Exited</td>
      <td>False</td>
      <td>96.0</td>
      <td>89.0</td>
      <td>96</td>
      <td>single</td>
      <td>False</td>
      <td>194543.0</td>
      <td>3</td>
      <td>False</td>
      <td>False</td>
      <td>3.242383</td>
    </tr>
    <tr>
      <th>4</th>
      <td>el merengue | marshmello &amp; manuel turizo</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>2024-05-18</td>
      <td>2024-11-03</td>
      <td>5</td>
      <td>21</td>
      <td>170</td>
      <td>170</td>
      <td>169</td>
      <td>5</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>13.005882</td>
      <td>10.0</td>
      <td>40</td>
      <td>87</td>
      <td>0.511765</td>
      <td>1</td>
      <td>0</td>
      <td>-0.821429</td>
      <td>Exited</td>
      <td>False</td>
      <td>91.0</td>
      <td>89.0</td>
      <td>92</td>
      <td>single</td>
      <td>False</td>
      <td>189668.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.161133</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>570</th>
      <td>que asco de todo | quevedo</td>
      <td>QUE ASCO DE TODO</td>
      <td>Quevedo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>19</td>
      <td>35</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>19</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>28.750000</td>
      <td>30.5</td>
      <td>35</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>4.900000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>61.0</td>
      <td>66.0</td>
      <td>66</td>
      <td>album</td>
      <td>False</td>
      <td>190304.0</td>
      <td>18</td>
      <td>False</td>
      <td>False</td>
      <td>3.171733</td>
    </tr>
    <tr>
      <th>571</th>
      <td>qué pecao | manuel turizo</td>
      <td>Qué Pecao</td>
      <td>Manuel Turizo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>34</td>
      <td>44</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>34</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>39.000000</td>
      <td>39.0</td>
      <td>44</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>42.0</td>
      <td>55.0</td>
      <td>55</td>
      <td>album</td>
      <td>False</td>
      <td>230080.0</td>
      <td>12</td>
      <td>False</td>
      <td>False</td>
      <td>3.834667</td>
    </tr>
    <tr>
      <th>572</th>
      <td>2am | sebastian yatra &amp; bad gyal</td>
      <td>2AM</td>
      <td>Sebastian Yatra &amp; Bad Gyal</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>41</td>
      <td>31</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>31</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>39.500000</td>
      <td>40.0</td>
      <td>47</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>-3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>55.0</td>
      <td>64.0</td>
      <td>64</td>
      <td>single</td>
      <td>False</td>
      <td>196426.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.273767</td>
    </tr>
    <tr>
      <th>573</th>
      <td>cosas pendientes | maluma</td>
      <td>Cosas Pendientes</td>
      <td>Maluma</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>48</td>
      <td>37</td>
      <td>2</td>
      <td>4</td>
      <td>3</td>
      <td>37</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>42.500000</td>
      <td>42.5</td>
      <td>48</td>
      <td>0</td>
      <td>0.000000</td>
      <td>2</td>
      <td>1</td>
      <td>-3.666667</td>
      <td>New Entry</td>
      <td>True</td>
      <td>64.0</td>
      <td>73.0</td>
      <td>73</td>
      <td>single</td>
      <td>False</td>
      <td>184462.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.074367</td>
    </tr>
    <tr>
      <th>574</th>
      <td>ma meilleure ennemie (from the series arcane l...</td>
      <td>Ma Meilleure Ennemie (from the series Arcane L...</td>
      <td>Stromae &amp; Pomme &amp; Arcane</td>
      <td>2025-11-27</td>
      <td>2025-11-27</td>
      <td>38</td>
      <td>38</td>
      <td>1</td>
      <td>1</td>
      <td>0</td>
      <td>38</td>
      <td>2025-11-27</td>
      <td>0</td>
      <td>38.000000</td>
      <td>38.0</td>
      <td>38</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>NaN</td>
      <td>New Entry</td>
      <td>True</td>
      <td>77.0</td>
      <td>77.0</td>
      <td>77</td>
      <td>single</td>
      <td>False</td>
      <td>147973.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>2.466217</td>
    </tr>
  </tbody>
</table>
<p>575 rows × 33 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-e5d5e366-0e8f-489d-be80-2cc9234b88ec')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-e5d5e366-0e8f-489d-be80-2cc9234b88ec button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-e5d5e366-0e8f-489d-be80-2cc9234b88ec');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_909aeb0a-b0f0-429e-854b-c3be83e86e35">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('life1')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_909aeb0a-b0f0-429e-854b-c3be83e86e35 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('life1');
      }
      })();
    </script>
  </div>

    </div>
  </div>





```python
# from google.colab import files
# life1.to_csv('life2.csv')
# files.download('life2.csv')


```

# **Phase 4 – Playlist Rotation and Churn Analysis**




```python
# Ensure date and song identity columns exist
df["date"] = pd.to_datetime(df["date"])

if "song_key" not in df.columns:
    df["song_key"] = (
        df["song"].astype(str).str.lower().str.strip()
        + " | " +
        df["artist"].astype(str).str.lower().str.strip()
    )

# Compare consecutive available snapshots
snapshots = {
    date: set(group["song_key"])
    for date, group in df.groupby("date")
}

dates = sorted(snapshots)
results = []

for i in range(1, len(dates)):
    prev = snapshots[dates[i-1]]
    curr = snapshots[dates[i]]

    entries = curr - prev
    exits = prev - curr

    results.append({
        "date": dates[i],
        "new_entries": len(entries),
        "exits": len(exits),
        "retained": len(curr & prev),
        "turnover_rate": len(entries) / 50 * 100,
        "retention_rate": len(curr & prev) / 50 * 100
    })

rotation_df = pd.DataFrame(results)

# Monthly analysis
rotation_df["month"] = (
    rotation_df["date"].dt.to_period("M").astype(str)
)

monthly_rotation = (
    rotation_df.groupby("month")
    .agg(
        avg_entries=("new_entries", "mean"),
        avg_turnover=("turnover_rate", "mean"),
        avg_retention=("retention_rate", "mean")
    ).reset_index()
)

display(rotation_df.head())
display(monthly_rotation)
```



  <div id="df-2735ee35-184d-4875-b0fd-d2913e6f1314" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>date</th>
      <th>new_entries</th>
      <th>exits</th>
      <th>retained</th>
      <th>turnover_rate</th>
      <th>retention_rate</th>
      <th>month</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2024-05-19</td>
      <td>0</td>
      <td>0</td>
      <td>50</td>
      <td>0.0</td>
      <td>100.0</td>
      <td>2024-05</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2024-05-20</td>
      <td>0</td>
      <td>0</td>
      <td>50</td>
      <td>0.0</td>
      <td>100.0</td>
      <td>2024-05</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2024-05-21</td>
      <td>4</td>
      <td>4</td>
      <td>46</td>
      <td>8.0</td>
      <td>92.0</td>
      <td>2024-05</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2024-05-22</td>
      <td>1</td>
      <td>1</td>
      <td>49</td>
      <td>2.0</td>
      <td>98.0</td>
      <td>2024-05</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2024-05-23</td>
      <td>0</td>
      <td>0</td>
      <td>50</td>
      <td>0.0</td>
      <td>100.0</td>
      <td>2024-05</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-2735ee35-184d-4875-b0fd-d2913e6f1314')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-2735ee35-184d-4875-b0fd-d2913e6f1314 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-2735ee35-184d-4875-b0fd-d2913e6f1314');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>





  <div id="df-79be2c17-4b6f-473d-9d8a-825f2d66ef6a" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>month</th>
      <th>avg_entries</th>
      <th>avg_turnover</th>
      <th>avg_retention</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2024-05</td>
      <td>1.538462</td>
      <td>3.076923</td>
      <td>96.923077</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2024-06</td>
      <td>1.200000</td>
      <td>2.400000</td>
      <td>97.600000</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2024-07</td>
      <td>1.000000</td>
      <td>2.000000</td>
      <td>98.000000</td>
    </tr>
    <tr>
      <th>3</th>
      <td>2024-08</td>
      <td>1.064516</td>
      <td>2.129032</td>
      <td>97.870968</td>
    </tr>
    <tr>
      <th>4</th>
      <td>2024-09</td>
      <td>1.333333</td>
      <td>2.666667</td>
      <td>97.333333</td>
    </tr>
    <tr>
      <th>5</th>
      <td>2024-10</td>
      <td>1.903226</td>
      <td>3.806452</td>
      <td>96.193548</td>
    </tr>
    <tr>
      <th>6</th>
      <td>2024-11</td>
      <td>1.500000</td>
      <td>3.000000</td>
      <td>97.000000</td>
    </tr>
    <tr>
      <th>7</th>
      <td>2024-12</td>
      <td>2.161290</td>
      <td>4.322581</td>
      <td>95.677419</td>
    </tr>
    <tr>
      <th>8</th>
      <td>2025-01</td>
      <td>2.032258</td>
      <td>4.064516</td>
      <td>95.935484</td>
    </tr>
    <tr>
      <th>9</th>
      <td>2025-02</td>
      <td>0.964286</td>
      <td>1.928571</td>
      <td>98.071429</td>
    </tr>
    <tr>
      <th>10</th>
      <td>2025-03</td>
      <td>1.857143</td>
      <td>3.714286</td>
      <td>96.285714</td>
    </tr>
    <tr>
      <th>11</th>
      <td>2025-04</td>
      <td>2.666667</td>
      <td>5.333333</td>
      <td>94.666667</td>
    </tr>
    <tr>
      <th>12</th>
      <td>2025-05</td>
      <td>1.709677</td>
      <td>3.419355</td>
      <td>96.580645</td>
    </tr>
    <tr>
      <th>13</th>
      <td>2025-06</td>
      <td>1.900000</td>
      <td>3.800000</td>
      <td>96.200000</td>
    </tr>
    <tr>
      <th>14</th>
      <td>2025-07</td>
      <td>1.566667</td>
      <td>3.133333</td>
      <td>96.866667</td>
    </tr>
    <tr>
      <th>15</th>
      <td>2025-08</td>
      <td>1.900000</td>
      <td>3.800000</td>
      <td>96.200000</td>
    </tr>
    <tr>
      <th>16</th>
      <td>2025-09</td>
      <td>1.500000</td>
      <td>3.000000</td>
      <td>97.000000</td>
    </tr>
    <tr>
      <th>17</th>
      <td>2025-10</td>
      <td>1.612903</td>
      <td>3.225806</td>
      <td>96.774194</td>
    </tr>
    <tr>
      <th>18</th>
      <td>2025-11</td>
      <td>3.370370</td>
      <td>6.740741</td>
      <td>93.259259</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-79be2c17-4b6f-473d-9d8a-825f2d66ef6a')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-79be2c17-4b6f-473d-9d8a-825f2d66ef6a button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-79be2c17-4b6f-473d-9d8a-825f2d66ef6a');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_255d5f06-bc25-4304-b04c-9796fc22f940">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('monthly_rotation')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_255d5f06-bc25-4304-b04c-9796fc22f940 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('monthly_rotation');
      }
      })();
    </script>
  </div>

    </div>
  </div>




```python
rotation_df.to_csv("daily_playlist_rotation.csv", index=False)
monthly_rotation.to_csv("monthly_playlist_rotation.csv", index=False)
```

# **Phase 5 – Attribute Comparison & Statistical Analysis**

# 5.1 Extractions of numeric columns


```python
# Use existing Phase 3 lifecycle dataframe
phase5 = life1.copy()

# Convert numerical columns
numeric_cols = [
    "observed_days",
    "calendar_span_days_inclusive",
    "peak_position",
    "average_position",
    "popularity_peak",
    "duration_min",
    "total_tracks",
    "top10_share"
]

for col in numeric_cols:
    phase5[col] = pd.to_numeric(
        phase5[col], errors="coerce"
    )

# Standardize categorical columns
phase5["album_type"] = (
    phase5["album_type"]
    .astype(str)
    .str.strip()
    .str.title()
)

phase5["is_explicit"] = (
    phase5["is_explicit"]
    .astype(str)
    .str.lower()
    .str.strip()
)

print("Total song identities:", len(phase5))
print("\nColumns:")
print(phase5.columns.tolist())

display(phase5.head())
```

    Total song identities: 575
    
    Columns:
    ['song_key', 'song', 'artist', 'entry_date', 'last_seen_date', 'entry_position', 'last_position', 'observed_days', 'calendar_span_days_inclusive', 'days_between_entry_and_last', 'peak_position', 'peak_date', 'days_to_peak', 'average_position', 'median_position', 'worst_position', 'top10_observed_days', 'top10_share', 'episode_count', 'reentry_count', 'last7_rank_slope', 'lifecycle_stage', 'currently_on_playlist', 'popularity_first', 'popularity_last', 'popularity_peak', 'album_type', 'is_explicit', 'duration_ms', 'total_tracks', 'album_type_conflict', 'explicit_conflict', 'duration_min']




  <div id="df-60bdfb92-6f53-47f9-9931-98506e728e6d" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_key</th>
      <th>song</th>
      <th>artist</th>
      <th>entry_date</th>
      <th>last_seen_date</th>
      <th>entry_position</th>
      <th>last_position</th>
      <th>observed_days</th>
      <th>calendar_span_days_inclusive</th>
      <th>days_between_entry_and_last</th>
      <th>peak_position</th>
      <th>peak_date</th>
      <th>days_to_peak</th>
      <th>average_position</th>
      <th>median_position</th>
      <th>worst_position</th>
      <th>top10_observed_days</th>
      <th>top10_share</th>
      <th>episode_count</th>
      <th>reentry_count</th>
      <th>last7_rank_slope</th>
      <th>lifecycle_stage</th>
      <th>currently_on_playlist</th>
      <th>popularity_first</th>
      <th>popularity_last</th>
      <th>popularity_peak</th>
      <th>album_type</th>
      <th>is_explicit</th>
      <th>duration_ms</th>
      <th>total_tracks</th>
      <th>album_type_conflict</th>
      <th>explicit_conflict</th>
      <th>duration_min</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>2024-05-18</td>
      <td>2025-05-03</td>
      <td>1</td>
      <td>45</td>
      <td>207</td>
      <td>351</td>
      <td>350</td>
      <td>1</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.101449</td>
      <td>17.0</td>
      <td>50</td>
      <td>38</td>
      <td>0.183575</td>
      <td>8</td>
      <td>7</td>
      <td>-0.043467</td>
      <td>Exited</td>
      <td>False</td>
      <td>84.0</td>
      <td>63.0</td>
      <td>85</td>
      <td>Single</td>
      <td>false</td>
      <td>190909.0</td>
      <td>1</td>
      <td>True</td>
      <td>False</td>
      <td>3.181817</td>
    </tr>
    <tr>
      <th>1</th>
      <td>el tonto | lola indigo</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>2024-05-18</td>
      <td>2025-01-10</td>
      <td>2</td>
      <td>50</td>
      <td>205</td>
      <td>238</td>
      <td>237</td>
      <td>2</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.965854</td>
      <td>19.0</td>
      <td>50</td>
      <td>37</td>
      <td>0.180488</td>
      <td>5</td>
      <td>4</td>
      <td>0.535714</td>
      <td>Exited</td>
      <td>False</td>
      <td>83.0</td>
      <td>75.0</td>
      <td>84</td>
      <td>Album</td>
      <td>false</td>
      <td>187986.0</td>
      <td>11</td>
      <td>False</td>
      <td>False</td>
      <td>3.133100</td>
    </tr>
    <tr>
      <th>2</th>
      <td>acróstico | shakira</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>2024-05-18</td>
      <td>2024-07-09</td>
      <td>3</td>
      <td>50</td>
      <td>53</td>
      <td>53</td>
      <td>52</td>
      <td>1</td>
      <td>2024-05-19</td>
      <td>1</td>
      <td>18.339623</td>
      <td>18.0</td>
      <td>50</td>
      <td>21</td>
      <td>0.396226</td>
      <td>1</td>
      <td>0</td>
      <td>0.714286</td>
      <td>Exited</td>
      <td>False</td>
      <td>81.0</td>
      <td>92.0</td>
      <td>92</td>
      <td>Single</td>
      <td>false</td>
      <td>170785.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>2.846417</td>
    </tr>
    <tr>
      <th>3</th>
      <td>beso | rosalía &amp; rauw alejandro</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>2024-05-18</td>
      <td>2024-10-06</td>
      <td>4</td>
      <td>47</td>
      <td>142</td>
      <td>142</td>
      <td>141</td>
      <td>4</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>21.929577</td>
      <td>20.0</td>
      <td>49</td>
      <td>19</td>
      <td>0.133803</td>
      <td>1</td>
      <td>0</td>
      <td>-0.392857</td>
      <td>Exited</td>
      <td>False</td>
      <td>96.0</td>
      <td>89.0</td>
      <td>96</td>
      <td>Single</td>
      <td>false</td>
      <td>194543.0</td>
      <td>3</td>
      <td>False</td>
      <td>False</td>
      <td>3.242383</td>
    </tr>
    <tr>
      <th>4</th>
      <td>el merengue | marshmello &amp; manuel turizo</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>2024-05-18</td>
      <td>2024-11-03</td>
      <td>5</td>
      <td>21</td>
      <td>170</td>
      <td>170</td>
      <td>169</td>
      <td>5</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>13.005882</td>
      <td>10.0</td>
      <td>40</td>
      <td>87</td>
      <td>0.511765</td>
      <td>1</td>
      <td>0</td>
      <td>-0.821429</td>
      <td>Exited</td>
      <td>False</td>
      <td>91.0</td>
      <td>89.0</td>
      <td>92</td>
      <td>Single</td>
      <td>false</td>
      <td>189668.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.161133</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-60bdfb92-6f53-47f9-9931-98506e728e6d')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-60bdfb92-6f53-47f9-9931-98506e728e6d button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-60bdfb92-6f53-47f9-9931-98506e728e6d');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>




```python
# from google.colab import files
# phase5.to_csv('phase5.csv')
# files.download('phase5.csv')
```


```python
life1
```





  <div id="df-57bf3c93-4f87-45db-9379-6571ac2cb6ce" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_key</th>
      <th>song</th>
      <th>artist</th>
      <th>entry_date</th>
      <th>last_seen_date</th>
      <th>entry_position</th>
      <th>last_position</th>
      <th>observed_days</th>
      <th>calendar_span_days_inclusive</th>
      <th>days_between_entry_and_last</th>
      <th>peak_position</th>
      <th>peak_date</th>
      <th>days_to_peak</th>
      <th>average_position</th>
      <th>median_position</th>
      <th>worst_position</th>
      <th>top10_observed_days</th>
      <th>top10_share</th>
      <th>episode_count</th>
      <th>reentry_count</th>
      <th>last7_rank_slope</th>
      <th>lifecycle_stage</th>
      <th>currently_on_playlist</th>
      <th>popularity_first</th>
      <th>popularity_last</th>
      <th>popularity_peak</th>
      <th>album_type</th>
      <th>is_explicit</th>
      <th>duration_ms</th>
      <th>total_tracks</th>
      <th>album_type_conflict</th>
      <th>explicit_conflict</th>
      <th>duration_min</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>supernova | saiko</td>
      <td>Supernova</td>
      <td>Saiko</td>
      <td>2024-05-18</td>
      <td>2025-05-03</td>
      <td>1</td>
      <td>45</td>
      <td>207</td>
      <td>351</td>
      <td>350</td>
      <td>1</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.101449</td>
      <td>17.0</td>
      <td>50</td>
      <td>38</td>
      <td>0.183575</td>
      <td>8</td>
      <td>7</td>
      <td>-0.043467</td>
      <td>Exited</td>
      <td>False</td>
      <td>84.0</td>
      <td>63.0</td>
      <td>85</td>
      <td>single</td>
      <td>False</td>
      <td>190909.0</td>
      <td>1</td>
      <td>True</td>
      <td>False</td>
      <td>3.181817</td>
    </tr>
    <tr>
      <th>1</th>
      <td>el tonto | lola indigo</td>
      <td>EL TONTO</td>
      <td>Lola Indigo</td>
      <td>2024-05-18</td>
      <td>2025-01-10</td>
      <td>2</td>
      <td>50</td>
      <td>205</td>
      <td>238</td>
      <td>237</td>
      <td>2</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>24.965854</td>
      <td>19.0</td>
      <td>50</td>
      <td>37</td>
      <td>0.180488</td>
      <td>5</td>
      <td>4</td>
      <td>0.535714</td>
      <td>Exited</td>
      <td>False</td>
      <td>83.0</td>
      <td>75.0</td>
      <td>84</td>
      <td>album</td>
      <td>False</td>
      <td>187986.0</td>
      <td>11</td>
      <td>False</td>
      <td>False</td>
      <td>3.133100</td>
    </tr>
    <tr>
      <th>2</th>
      <td>acróstico | shakira</td>
      <td>Acróstico</td>
      <td>Shakira</td>
      <td>2024-05-18</td>
      <td>2024-07-09</td>
      <td>3</td>
      <td>50</td>
      <td>53</td>
      <td>53</td>
      <td>52</td>
      <td>1</td>
      <td>2024-05-19</td>
      <td>1</td>
      <td>18.339623</td>
      <td>18.0</td>
      <td>50</td>
      <td>21</td>
      <td>0.396226</td>
      <td>1</td>
      <td>0</td>
      <td>0.714286</td>
      <td>Exited</td>
      <td>False</td>
      <td>81.0</td>
      <td>92.0</td>
      <td>92</td>
      <td>single</td>
      <td>False</td>
      <td>170785.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>2.846417</td>
    </tr>
    <tr>
      <th>3</th>
      <td>beso | rosalía &amp; rauw alejandro</td>
      <td>BESO</td>
      <td>ROSALÍA &amp; Rauw Alejandro</td>
      <td>2024-05-18</td>
      <td>2024-10-06</td>
      <td>4</td>
      <td>47</td>
      <td>142</td>
      <td>142</td>
      <td>141</td>
      <td>4</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>21.929577</td>
      <td>20.0</td>
      <td>49</td>
      <td>19</td>
      <td>0.133803</td>
      <td>1</td>
      <td>0</td>
      <td>-0.392857</td>
      <td>Exited</td>
      <td>False</td>
      <td>96.0</td>
      <td>89.0</td>
      <td>96</td>
      <td>single</td>
      <td>False</td>
      <td>194543.0</td>
      <td>3</td>
      <td>False</td>
      <td>False</td>
      <td>3.242383</td>
    </tr>
    <tr>
      <th>4</th>
      <td>el merengue | marshmello &amp; manuel turizo</td>
      <td>El Merengue</td>
      <td>Marshmello &amp; Manuel Turizo</td>
      <td>2024-05-18</td>
      <td>2024-11-03</td>
      <td>5</td>
      <td>21</td>
      <td>170</td>
      <td>170</td>
      <td>169</td>
      <td>5</td>
      <td>2024-05-18</td>
      <td>0</td>
      <td>13.005882</td>
      <td>10.0</td>
      <td>40</td>
      <td>87</td>
      <td>0.511765</td>
      <td>1</td>
      <td>0</td>
      <td>-0.821429</td>
      <td>Exited</td>
      <td>False</td>
      <td>91.0</td>
      <td>89.0</td>
      <td>92</td>
      <td>single</td>
      <td>False</td>
      <td>189668.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.161133</td>
    </tr>
    <tr>
      <th>...</th>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
      <td>...</td>
    </tr>
    <tr>
      <th>570</th>
      <td>que asco de todo | quevedo</td>
      <td>QUE ASCO DE TODO</td>
      <td>Quevedo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>19</td>
      <td>35</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>19</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>28.750000</td>
      <td>30.5</td>
      <td>35</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>4.900000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>61.0</td>
      <td>66.0</td>
      <td>66</td>
      <td>album</td>
      <td>False</td>
      <td>190304.0</td>
      <td>18</td>
      <td>False</td>
      <td>False</td>
      <td>3.171733</td>
    </tr>
    <tr>
      <th>571</th>
      <td>qué pecao | manuel turizo</td>
      <td>Qué Pecao</td>
      <td>Manuel Turizo</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>34</td>
      <td>44</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>34</td>
      <td>2025-11-24</td>
      <td>0</td>
      <td>39.000000</td>
      <td>39.0</td>
      <td>44</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>42.0</td>
      <td>55.0</td>
      <td>55</td>
      <td>album</td>
      <td>False</td>
      <td>230080.0</td>
      <td>12</td>
      <td>False</td>
      <td>False</td>
      <td>3.834667</td>
    </tr>
    <tr>
      <th>572</th>
      <td>2am | sebastian yatra &amp; bad gyal</td>
      <td>2AM</td>
      <td>Sebastian Yatra &amp; Bad Gyal</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>41</td>
      <td>31</td>
      <td>4</td>
      <td>4</td>
      <td>3</td>
      <td>31</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>39.500000</td>
      <td>40.0</td>
      <td>47</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>-3.800000</td>
      <td>New Entry</td>
      <td>True</td>
      <td>55.0</td>
      <td>64.0</td>
      <td>64</td>
      <td>single</td>
      <td>False</td>
      <td>196426.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.273767</td>
    </tr>
    <tr>
      <th>573</th>
      <td>cosas pendientes | maluma</td>
      <td>Cosas Pendientes</td>
      <td>Maluma</td>
      <td>2025-11-24</td>
      <td>2025-11-27</td>
      <td>48</td>
      <td>37</td>
      <td>2</td>
      <td>4</td>
      <td>3</td>
      <td>37</td>
      <td>2025-11-27</td>
      <td>3</td>
      <td>42.500000</td>
      <td>42.5</td>
      <td>48</td>
      <td>0</td>
      <td>0.000000</td>
      <td>2</td>
      <td>1</td>
      <td>-3.666667</td>
      <td>New Entry</td>
      <td>True</td>
      <td>64.0</td>
      <td>73.0</td>
      <td>73</td>
      <td>single</td>
      <td>False</td>
      <td>184462.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>3.074367</td>
    </tr>
    <tr>
      <th>574</th>
      <td>ma meilleure ennemie (from the series arcane l...</td>
      <td>Ma Meilleure Ennemie (from the series Arcane L...</td>
      <td>Stromae &amp; Pomme &amp; Arcane</td>
      <td>2025-11-27</td>
      <td>2025-11-27</td>
      <td>38</td>
      <td>38</td>
      <td>1</td>
      <td>1</td>
      <td>0</td>
      <td>38</td>
      <td>2025-11-27</td>
      <td>0</td>
      <td>38.000000</td>
      <td>38.0</td>
      <td>38</td>
      <td>0</td>
      <td>0.000000</td>
      <td>1</td>
      <td>0</td>
      <td>NaN</td>
      <td>New Entry</td>
      <td>True</td>
      <td>77.0</td>
      <td>77.0</td>
      <td>77</td>
      <td>single</td>
      <td>False</td>
      <td>147973.0</td>
      <td>1</td>
      <td>False</td>
      <td>False</td>
      <td>2.466217</td>
    </tr>
  </tbody>
</table>
<p>575 rows × 33 columns</p>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-57bf3c93-4f87-45db-9379-6571ac2cb6ce')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-57bf3c93-4f87-45db-9379-6571ac2cb6ce button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-57bf3c93-4f87-45db-9379-6571ac2cb6ce');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_70c71fd5-e3c5-4374-961a-2753dd904a01">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('life1')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_70c71fd5-e3c5-4374-961a-2753dd904a01 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('life1');
      }
      })();
    </script>
  </div>

    </div>
  </div>




**Observation**

We compared songs using these main performance measures:
- observed_days: number of playlist snapshots in which a song appeared.
- peak_position: best rank achieved (lower number is better).
- popularity_peak: highest recorded popularity.
- top10_share: proportion of a song's observed appearances in the Top 10.

# 5.2 Explicit vs non-explicit songs
Do explicit songs have different playlist longevity or performance compared with clean songs?


```python
explicit_comparison = (
    phase5.groupby("is_explicit")
    .agg(
        song_count=("song_key", "count"),
        avg_tenure=("observed_days", "mean"),
        median_tenure=("observed_days", "median"),
        avg_peak_position=("peak_position", "mean"),
        avg_popularity=("popularity_peak", "mean"),
        avg_top10_share=("top10_share", "mean")
    )
    .round(2)
)

display(explicit_comparison)
```



  <div id="df-74d4a219-9040-450b-a298-cd08e177e235" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_count</th>
      <th>avg_tenure</th>
      <th>median_tenure</th>
      <th>avg_peak_position</th>
      <th>avg_popularity</th>
      <th>avg_top10_share</th>
    </tr>
    <tr>
      <th>is_explicit</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>false</th>
      <td>321</td>
      <td>50.01</td>
      <td>13.0</td>
      <td>22.26</td>
      <td>74.41</td>
      <td>0.12</td>
    </tr>
    <tr>
      <th>true</th>
      <td>254</td>
      <td>45.85</td>
      <td>12.5</td>
      <td>21.20</td>
      <td>74.08</td>
      <td>0.09</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-74d4a219-9040-450b-a298-cd08e177e235')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-74d4a219-9040-450b-a298-cd08e177e235 button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-74d4a219-9040-450b-a298-cd08e177e235');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_e2beb5f8-34b2-495e-ac8b-5b92839c1c95">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('explicit_comparison')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_e2beb5f8-34b2-495e-ac8b-5b92839c1c95 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('explicit_comparison');
      }
      })();
    </script>
  </div>

    </div>
  </div>



Graph 1 – Explicit vs non-explicit longevity


```python
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=phase5,
    x="is_explicit",
    y="observed_days"
)

plt.title("Playlist Tenure: Explicit vs Non-Explicit Songs")
plt.xlabel("Explicit Content")
plt.ylabel("Observed Playlist Days")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_120_0.png)
    



```python
# Stastical significance test
from scipy.stats import mannwhitneyu

explicit = phase5.loc[
    phase5["is_explicit"] == "true",
    "observed_days"
].dropna()

clean = phase5.loc[
    phase5["is_explicit"] == "false",
    "observed_days"
].dropna()

stat, p_value = mannwhitneyu(
    explicit,
    clean,
    alternative="two-sided"
)

print("Mann-Whitney U statistic:", round(stat, 2))
print("P-value:", round(p_value, 4))
```

    Mann-Whitney U statistic: 38991.0
    P-value: 0.3685


**Observation **

If explicit songs have a higher median, they tended to appear in more snapshots in this dataset. This does not establish that explicit content causes longer playlist retention.
- P-value below 0.05: evidence of a difference in the tenure distributions.
- P-value 0.05 or above: insufficient evidence of a difference.

# 5.3 Singles vs album track

Do songs released as singles perform differently from tracks belonging to albums?


```python
album_comparison = (
    phase5[
        phase5["album_type"].isin(["Single", "Album"])
    ]
    .groupby("album_type")
    .agg(
        song_count=("song_key", "count"),
        avg_tenure=("observed_days", "mean"),
        median_tenure=("observed_days", "median"),
        avg_peak_position=("peak_position", "mean"),
        avg_popularity=("popularity_peak", "mean"),
        avg_top10_share=("top10_share", "mean")
    )
    .round(2)
)

display(album_comparison)
```



  <div id="df-85ea7d62-f781-4ee7-aa86-5df478901eaa" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_count</th>
      <th>avg_tenure</th>
      <th>median_tenure</th>
      <th>avg_peak_position</th>
      <th>avg_popularity</th>
      <th>avg_top10_share</th>
    </tr>
    <tr>
      <th>album_type</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Album</th>
      <td>300</td>
      <td>39.15</td>
      <td>7.0</td>
      <td>22.55</td>
      <td>70.92</td>
      <td>0.10</td>
    </tr>
    <tr>
      <th>Single</th>
      <td>275</td>
      <td>58.01</td>
      <td>25.0</td>
      <td>20.97</td>
      <td>77.91</td>
      <td>0.12</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-85ea7d62-f781-4ee7-aa86-5df478901eaa')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-85ea7d62-f781-4ee7-aa86-5df478901eaa button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-85ea7d62-f781-4ee7-aa86-5df478901eaa');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_f0c65221-74f2-4113-9fab-157f3dfbfbe5">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('album_comparison')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_f0c65221-74f2-4113-9fab-157f3dfbfbe5 button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('album_comparison');
      }
      })();
    </script>
  </div>

    </div>
  </div>



Graph 2 – Album type vs playlist tenure


```python
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=phase5[
        phase5["album_type"].isin(["Single", "Album"])
    ],
    x="album_type",
    y="observed_days"
)

plt.title("Playlist Tenure by Album Type")
plt.xlabel("Album Type")
plt.ylabel("Observed Playlist Days")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_126_0.png)
    



```python
# Significance test
single = phase5.loc[
    phase5["album_type"] == "Single",
    "observed_days"
].dropna()

album = phase5.loc[
    phase5["album_type"] == "Album",
    "observed_days"
].dropna()

stat, p_value = mannwhitneyu(
    single,
    album,
    alternative="two-sided"
)

print("Mann-Whitney U statistic:", round(stat, 2))
print("P-value:", round(p_value, 4))
```

    Mann-Whitney U statistic: 50951.5
    P-value: 0.0


**Observation**

Compare the median observed days for singles and album tracks. This helps identify which release type is associated with longer playlist presence.

# 5.4 Song duration vs playlist longevity

Does song duration have any relationship with how long a song remains on the playlist?


```python
duration_correlation = phase5[
    [
        "duration_min",
        "observed_days",
        "popularity_peak"
    ]
].corr(method="spearman")

display(duration_correlation.round(3))
```



  <div id="df-bd65a627-a1f1-4ac7-979d-1aac2d20816c" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>duration_min</th>
      <th>observed_days</th>
      <th>popularity_peak</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>duration_min</th>
      <td>1.000</td>
      <td>0.09</td>
      <td>0.097</td>
    </tr>
    <tr>
      <th>observed_days</th>
      <td>0.090</td>
      <td>1.00</td>
      <td>0.660</td>
    </tr>
    <tr>
      <th>popularity_peak</th>
      <td>0.097</td>
      <td>0.66</td>
      <td>1.000</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-bd65a627-a1f1-4ac7-979d-1aac2d20816c')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-bd65a627-a1f1-4ac7-979d-1aac2d20816c button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-bd65a627-a1f1-4ac7-979d-1aac2d20816c');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


    </div>
  </div>



Duration vs observed tenure


```python
from scipy.stats import spearmanr

duration_data = phase5[
    ["duration_min", "observed_days"]
].dropna()

corr, p_value = spearmanr(
    duration_data["duration_min"],
    duration_data["observed_days"]
)

print("Spearman Correlation:", round(corr, 4))
print("P-value:", round(p_value, 4))
print("Sample Size:", len(duration_data))
```

    Spearman Correlation: 0.0904
    P-value: 0.0301
    Sample Size: 575



```python
# Vizualzation

plt.figure(figsize=(9, 5))

sns.regplot(
    data=phase5,
    x="duration_min",
    y="observed_days",
    scatter_kws={"alpha": 0.4},
    line_kws={"color": "red"}
)

plt.title("Song Duration vs Playlist Tenure")
plt.xlabel("Song Duration (Minutes)")
plt.ylabel("Observed Playlist Days")

plt.tight_layout()
plt.show()

```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_133_0.png)
    


**Observation**

Look at the direction and strength of the correlation. A value near zero indicates little monotonic association between duration and observed tenure.

# 5.5 Album size vs playlist longevity

Do songs associated with larger albums have different playlist longevity?


```python
phase5["album_size_group"] = pd.cut(
    phase5["total_tracks"],
    bins=[0, 5, 10, 20, float("inf")],
    labels=["1–5", "6–10", "11–20", "Above 20"]
)

album_size_comparison = (
    phase5.groupby(
        "album_size_group",
        observed=True
    )
    .agg(
        song_count=("song_key", "count"),
        avg_tenure=("observed_days", "mean"),
        median_tenure=("observed_days", "median"),
        avg_popularity=("popularity_peak", "mean")
    )
    .round(2)
)

display(album_size_comparison)
```



  <div id="df-6eb958a1-ac9f-4b45-8f6b-e3e950f0786b" class="colab-df-container">
    <div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>song_count</th>
      <th>avg_tenure</th>
      <th>median_tenure</th>
      <th>avg_popularity</th>
    </tr>
    <tr>
      <th>album_size_group</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1–5</th>
      <td>267</td>
      <td>59.34</td>
      <td>26.0</td>
      <td>78.54</td>
    </tr>
    <tr>
      <th>6–10</th>
      <td>57</td>
      <td>35.68</td>
      <td>13.0</td>
      <td>65.67</td>
    </tr>
    <tr>
      <th>11–20</th>
      <td>209</td>
      <td>37.74</td>
      <td>6.0</td>
      <td>71.66</td>
    </tr>
    <tr>
      <th>Above 20</th>
      <td>42</td>
      <td>46.10</td>
      <td>8.0</td>
      <td>71.76</td>
    </tr>
  </tbody>
</table>
</div>
    <div class="colab-df-buttons">

  <div class="colab-df-container">
    <button class="colab-df-convert" onclick="convertToInteractive('df-6eb958a1-ac9f-4b45-8f6b-e3e950f0786b')"
            title="Convert this dataframe to an interactive table."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px" viewBox="0 -960 960 960">
    <path d="M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z"/>
  </svg>
    </button>

  <style>
    .colab-df-container {
      display:flex;
      gap: 12px;
    }

    .colab-df-convert {
      background-color: #E8F0FE;
      border: none;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      fill: #1967D2;
      height: 32px;
      padding: 0 0 0 0;
      width: 32px;
    }

    .colab-df-convert:hover {
      background-color: #E2EBFA;
      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
      fill: #174EA6;
    }

    .colab-df-buttons div {
      margin-bottom: 4px;
    }

    [theme=dark] .colab-df-convert {
      background-color: #3B4455;
      fill: #D2E3FC;
    }

    [theme=dark] .colab-df-convert:hover {
      background-color: #434B5C;
      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
      fill: #FFFFFF;
    }
  </style>

    <script>
      const buttonEl =
        document.querySelector('#df-6eb958a1-ac9f-4b45-8f6b-e3e950f0786b button.colab-df-convert');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      async function convertToInteractive(key) {
        const element = document.querySelector('#df-6eb958a1-ac9f-4b45-8f6b-e3e950f0786b');
        const dataTable =
          await google.colab.kernel.invokeFunction('convertToInteractive',
                                                    [key], {});
        if (!dataTable) return;

        const docLinkHtml = 'Like what you see? Visit the ' +
          '<a target="_blank" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'
          + ' to learn more about interactive tables.';
        element.innerHTML = '';
        dataTable['output_type'] = 'display_data';
        await google.colab.output.renderOutput(dataTable, element);
        const docLink = document.createElement('div');
        docLink.innerHTML = docLinkHtml;
        element.appendChild(docLink);
      }
    </script>
  </div>


  <div id="id_d93db502-a170-49ad-8534-06e4da969cda">
    <style>
      .colab-df-generate {
        background-color: #E8F0FE;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        display: none;
        fill: #1967D2;
        height: 32px;
        padding: 0 0 0 0;
        width: 32px;
      }

      .colab-df-generate:hover {
        background-color: #E2EBFA;
        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);
        fill: #174EA6;
      }

      [theme=dark] .colab-df-generate {
        background-color: #3B4455;
        fill: #D2E3FC;
      }

      [theme=dark] .colab-df-generate:hover {
        background-color: #434B5C;
        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);
        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));
        fill: #FFFFFF;
      }
    </style>
    <button class="colab-df-generate" onclick="generateWithVariable('album_size_comparison')"
            title="Generate code using this dataframe."
            style="display:none;">

  <svg xmlns="http://www.w3.org/2000/svg" height="24px"viewBox="0 0 24 24"
       width="24px">
    <path d="M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z"/>
  </svg>
    </button>
    <script>
      (() => {
      const buttonEl =
        document.querySelector('#id_d93db502-a170-49ad-8534-06e4da969cda button.colab-df-generate');
      buttonEl.style.display =
        google.colab.kernel.accessAllowed ? 'block' : 'none';

      buttonEl.onclick = () => {
        google.colab.notebook.generateWithVariable('album_size_comparison');
      }
      })();
    </script>
  </div>

    </div>
  </div>



Graph 4 – Album size vs playlist tenure


```python
album_plot_data = phase5.dropna(
    subset=["album_size_group", "observed_days"]
)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=album_plot_data,
    x="album_size_group",
    y="observed_days",
    errorbar=None
)

plt.title("Average Playlist Tenure by Album Size")
plt.xlabel("Number of Tracks in Album")
plt.ylabel("Average Observed Days")

plt.tight_layout()
plt.show()
```


    
![png](Atlantic_Rec_EDA_files/Atlantic_Rec_EDA_138_0.png)
    



```python
# # Save statistical comparison tables
# explicit_comparison.to_csv(
#     "explicit_comparison.csv"
# )

# album_comparison.to_csv(
#     "album_comparison.csv"
# )

# duration_correlation.to_csv(
#     "duration_correlation.csv"
# )

# album_size_comparison.to_csv(
#     "album_size_comparison.csv"
# )

# # Save complete Phase 5 dataset
# phase5.to_csv(
#     "phase5_analysis_dataset.csv",
#     index=False
# )

# from google.colab import files
# files.download("phase5_analysis_dataset.csv")
# files.download("explicit_comparison.csv")
# files.download("album_comparison.csv")
# files.download("duration_correlation.csv")
# files.download("album_size_comparison.csv")

# print("All Phase 5 results saved successfully!")
```

**Observation**

Compare average tenure across album-size groups. Be careful: this describes the album associated with a song, not necessarily the number of songs from that album appearing on the playlist.

# **Phase 6 – Insights & Recommendations**

### 1. Playlist Longevity
- Approximately 64% of song identities remained observed for 30 days or less.
- Around 20.3% remained observed for more than 90 days.
- This indicates that the playlist contains both short-lived releases and a smaller group of long-running tracks.

### 2. Playlist Rotation
- Average playlist retention was approximately 96.55%.
- Average turnover was approximately 3.45%.
- The playlist experienced an unusually high turnover of 46% on 28 April 2025.
- Re-entry activity indicates that some songs return to the playlist after disappearing.

### 3. Content Maturity
- Non-explicit songs recorded slightly higher average and median tenure than explicit songs.
- However, the differences were small, and average popularity was almost identical.
- Content maturity alone does not appear to strongly distinguish playlist longevity.

### 4. Single vs Album Performance
- Singles recorded an average tenure of 58.01 days, compared with 39.15 days for album tracks.
- Median tenure was 25 days for singles and 7 days for album tracks.
- Singles also demonstrated higher average popularity.
- This suggests stronger playlist longevity for standalone releases in the observed data.

### 5. Song Duration and Popularity
- Song duration showed a very weak positive correlation with playlist longevity (+0.090).
- Duration therefore does not appear to be a strong standalone indicator of playlist retention.
- Peak popularity showed a stronger positive correlation with observed playlist days (+0.660).

### 6. Album Size and Playlist Performance
- Songs from releases containing 1–5 tracks recorded the highest average tenure (59.34 days).
- Songs from releases containing 6–10 tracks recorded the lowest average tenure (35.68 days).
- Smaller releases showed stronger observed playlist performance, although this relationship does not establish causation.

### Business Recommendations

1. **Early Promotion:** Monitor new releases closely during their first 7–30 days to identify songs with potential for sustained playlist performance.

2. **Single Release Strategy:** Consider prioritizing promising singles for playlist promotion, as singles demonstrated higher observed longevity than album tracks.

3. **Content Strategy:** Avoid assuming that explicit or non-explicit classification alone determines playlist performance.

4. **Popularity Monitoring:** Track popularity development alongside playlist position and tenure to identify songs with potential for sustained audience interest.

5. **Catalog Management:** Monitor long-running songs and returning tracks to identify opportunities for renewed promotion.

6. **Release Portfolio Analysis:** Compare the performance of songs across different release sizes, while considering popularity, artist reach, genre, and other factors.

### Limitations

- The dataset represents historical playlist snapshots rather than complete streaming activity.
- Observed days represent recorded playlist appearances and do not necessarily indicate continuous presence.
- Correlation does not establish causation.
- The analysis does not include all possible influencing factors, such as marketing expenditure, artist popularity, advertising, or social media activity.
- The first and last observation dates introduce left- and right-censoring.
- Some song metadata contains conflicting values across observations.


```python
from google.colab import drive, files

# Mount Google Drive
drive.mount('/content/drive')

# Convert to Markdown
!jupyter nbconvert --to markdown "/content/drive/MyDrive/Colab Notebooks/Atlantic_Rec_EDA.ipynb" --output-dir="/content"

# Download directly to your computer
files.download('/content/Atlantic_Rec_EDA.md')
```
