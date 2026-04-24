{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "9211698a-2bca-4dea-8c95-b4760603011e",
   "metadata": {},
   "source": [
    "# Part one data cleaning"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "7a3f1fcb-541a-4ebb-b71f-92d2737e0ea2",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "cfdb7da2-02b0-4234-994a-ee1bf6e4d106",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>PassengerId</th>\n",
       "      <th>Survived</th>\n",
       "      <th>Pclass</th>\n",
       "      <th>Name</th>\n",
       "      <th>Sex</th>\n",
       "      <th>Age</th>\n",
       "      <th>SibSp</th>\n",
       "      <th>Parch</th>\n",
       "      <th>Ticket</th>\n",
       "      <th>Fare</th>\n",
       "      <th>Cabin</th>\n",
       "      <th>Embarked</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>1</td>\n",
       "      <td>0</td>\n",
       "      <td>3</td>\n",
       "      <td>Braund, Mr. Owen Harris</td>\n",
       "      <td>male</td>\n",
       "      <td>22.0</td>\n",
       "      <td>1</td>\n",
       "      <td>0</td>\n",
       "      <td>A/5 21171</td>\n",
       "      <td>7.2500</td>\n",
       "      <td>NaN</td>\n",
       "      <td>S</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>2</td>\n",
       "      <td>1</td>\n",
       "      <td>1</td>\n",
       "      <td>Cumings, Mrs. John Bradley (Florence Briggs Th...</td>\n",
       "      <td>female</td>\n",
       "      <td>38.0</td>\n",
       "      <td>1</td>\n",
       "      <td>0</td>\n",
       "      <td>PC 17599</td>\n",
       "      <td>71.2833</td>\n",
       "      <td>C85</td>\n",
       "      <td>C</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>3</td>\n",
       "      <td>1</td>\n",
       "      <td>3</td>\n",
       "      <td>Heikkinen, Miss. Laina</td>\n",
       "      <td>female</td>\n",
       "      <td>26.0</td>\n",
       "      <td>0</td>\n",
       "      <td>0</td>\n",
       "      <td>STON/O2. 3101282</td>\n",
       "      <td>7.9250</td>\n",
       "      <td>NaN</td>\n",
       "      <td>S</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>4</td>\n",
       "      <td>1</td>\n",
       "      <td>1</td>\n",
       "      <td>Futrelle, Mrs. Jacques Heath (Lily May Peel)</td>\n",
       "      <td>female</td>\n",
       "      <td>35.0</td>\n",
       "      <td>1</td>\n",
       "      <td>0</td>\n",
       "      <td>113803</td>\n",
       "      <td>53.1000</td>\n",
       "      <td>C123</td>\n",
       "      <td>S</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>5</td>\n",
       "      <td>0</td>\n",
       "      <td>3</td>\n",
       "      <td>Allen, Mr. William Henry</td>\n",
       "      <td>male</td>\n",
       "      <td>35.0</td>\n",
       "      <td>0</td>\n",
       "      <td>0</td>\n",
       "      <td>373450</td>\n",
       "      <td>8.0500</td>\n",
       "      <td>NaN</td>\n",
       "      <td>S</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "   PassengerId  Survived  Pclass  \\\n",
       "0            1         0       3   \n",
       "1            2         1       1   \n",
       "2            3         1       3   \n",
       "3            4         1       1   \n",
       "4            5         0       3   \n",
       "\n",
       "                                                Name     Sex   Age  SibSp  \\\n",
       "0                            Braund, Mr. Owen Harris    male  22.0      1   \n",
       "1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1   \n",
       "2                             Heikkinen, Miss. Laina  female  26.0      0   \n",
       "3       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1   \n",
       "4                           Allen, Mr. William Henry    male  35.0      0   \n",
       "\n",
       "   Parch            Ticket     Fare Cabin Embarked  \n",
       "0      0         A/5 21171   7.2500   NaN        S  \n",
       "1      0          PC 17599  71.2833   C85        C  \n",
       "2      0  STON/O2. 3101282   7.9250   NaN        S  \n",
       "3      0            113803  53.1000  C123        S  \n",
       "4      0            373450   8.0500   NaN        S  "
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df = pd.read_csv(\"Titanic-Dataset.csv\")\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "6eb68c7a-4015-4293-8751-3edaabdb85dc",
   "metadata": {},
   "source": [
    "## identifying missing values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "84aa105d-2855-467e-9164-3ed0f84ca00f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "PassengerId      0\n",
       "Survived         0\n",
       "Pclass           0\n",
       "Name             0\n",
       "Sex              0\n",
       "Age            177\n",
       "SibSp            0\n",
       "Parch            0\n",
       "Ticket           0\n",
       "Fare             0\n",
       "Cabin          687\n",
       "Embarked         2\n",
       "dtype: int64"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.isnull().sum()\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "287b6637-a669-4fe3-be41-9257c5c805f5",
   "metadata": {},
   "source": [
    "###median/mode impute"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "bde26330-a9fb-48d6-8b11-e003566c027f",
   "metadata": {
    "scrolled": true
   },
   "outputs": [],
   "source": [
    "df.fillna({\n",
    "    'Age': df['Age'].median(),\n",
    "    'Fare': df['Fare'].median(),\n",
    "    'Embarked': df['Embarked'].mode()[0],\n",
    "    'Sex': df['Sex'].mode()[0],\n",
    "    'Pclass': df['Pclass'].mode()[0]\n",
    "}, inplace=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "560c3348-1d76-4081-9ef7-a0642a4bd389",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "count    891.000000\n",
       "mean      29.361582\n",
       "std       13.019697\n",
       "min        0.420000\n",
       "25%       22.000000\n",
       "50%       28.000000\n",
       "75%       35.000000\n",
       "max       80.000000\n",
       "Name: Age, dtype: float64"
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['Age'].describe()\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "3730f854-3406-4962-82f4-1af75fa5ea3f",
   "metadata": {},
   "source": [
    "### indicatiing missing colomns and not missing"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "7c182d69-f074-4c55-8170-ff253f045f4f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Survived    Complete\n",
       "Pclass      Complete\n",
       "Sex         Complete\n",
       "Age         Complete\n",
       "SibSp       Complete\n",
       "Parch       Complete\n",
       "Fare        Complete\n",
       "Cabin       Complete\n",
       "Embarked    Complete\n",
       "dtype: object"
      ]
     },
     "execution_count": 7,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.isnull().any().map({True: 'Missing', False: 'Complete'})"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "b00fa7bb-334a-4a1f-959f-6cda9b750757",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>Missing</th>\n",
       "      <th>Not Missing</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>Survived</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Pclass</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Sex</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Age</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>SibSp</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Parch</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Fare</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Cabin</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>Embarked</th>\n",
       "      <td>0</td>\n",
       "      <td>891</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "          Missing  Not Missing\n",
       "Survived        0          891\n",
       "Pclass          0          891\n",
       "Sex             0          891\n",
       "Age             0          891\n",
       "SibSp           0          891\n",
       "Parch           0          891\n",
       "Fare            0          891\n",
       "Cabin           0          891\n",
       "Embarked        0          891"
      ]
     },
     "execution_count": 8,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "missing_summary = pd.DataFrame({\n",
    "    'Missing': df.isnull().sum(),\n",
    "    'Not Missing': df.notnull().sum()\n",
    "})\n",
    "\n",
    "missing_summary"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "83ef5d24-9c47-428c-bd8f-083f631a82e5",
   "metadata": {},
   "source": [
    "### dropping columns with too many missing values"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "cfc6927c-1eae-48a2-85c6-d3a4fc4e991a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Survived    0.0\n",
       "Pclass      0.0\n",
       "Sex         0.0\n",
       "Age         0.0\n",
       "SibSp       0.0\n",
       "Parch       0.0\n",
       "Fare        0.0\n",
       "Cabin       0.0\n",
       "Embarked    0.0\n",
       "dtype: float64"
      ]
     },
     "execution_count": 9,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "missing_percent = df.isnull().sum() / len(df) * 100\n",
    "missing_percent"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "618fd04b-fefc-4efb-be20-657e9bdbabd0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Dropped columns: []\n"
     ]
    }
   ],
   "source": [
    "threshold = 0.5\n",
    "\n",
    "missing_ratio = df.isnull().mean()\n",
    "\n",
    "cols_to_keep = missing_ratio[missing_ratio < threshold].index\n",
    "cols_to_drop = missing_ratio[missing_ratio >= threshold].index\n",
    "\n",
    "df = df[cols_to_keep]\n",
    "\n",
    "print(\"Dropped columns:\", list(cols_to_drop))"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9a383952-2864-4ebe-8c4f-7ad5d268f322",
   "metadata": {},
   "source": [
    "### outlier handling\n",
    "## decting outlier using interquartile range"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "7bfe328e-8d4c-4ef7-9562-8e978b28ff69",
   "metadata": {},
   "outputs": [],
   "source": [
    "Q1 = df[['Age', 'Fare']].quantile(0.25)\n",
    "Q3 = df[['Age', 'Fare']].quantile(0.75)\n",
    "IQR = Q3 - Q1\n",
    "\n",
    "outliers = ((df[['Age', 'Fare']] < (Q1 - 1.5 * IQR)) |\n",
    "            (df[['Age', 'Fare']] > (Q3 + 1.5 * IQR)))"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a26f2c96-33b0-4a8e-9c93-c5c05d282b01",
   "metadata": {},
   "source": [
    "checking how many outliers"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "f4a63439-5b42-48ed-9a24-093362c0423a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Age      66\n",
       "Fare    116\n",
       "dtype: int64"
      ]
     },
     "execution_count": 15,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "outliers.sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9420577d-1ede-4dbe-a551-8450b8c2ddb1",
   "metadata": {},
   "source": [
    "## caping"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "2807256b-3287-46c3-88d2-9a8ed8c92584",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "\n",
    "lower_bound = Q1 - 1.5 * IQR\n",
    "upper_bound = Q3 + 1.5 * IQR\n",
    "\n",
    "df['Age'] = np.where(df['Age'] < lower_bound['Age'], lower_bound['Age'], df['Age'])\n",
    "df['Age'] = np.where(df['Age'] > upper_bound['Age'], upper_bound['Age'], df['Age'])\n",
    "\n",
    "df['Fare'] = np.where(df['Fare'] < lower_bound['Fare'], lower_bound['Fare'], df['Fare'])\n",
    "df['Fare'] = np.where(df['Fare'] > upper_bound['Fare'], upper_bound['Fare'], df['Fare'])"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e46c1421-6157-4794-b365-8f7ae0ccf463",
   "metadata": {},
   "source": [
    " ### data inconsitency"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "aac7441a-51f8-4192-b12f-00deadc23170",
   "metadata": {},
   "outputs": [],
   "source": [
    "df['Sex'] = df['Sex'].str.lower()  # convert all to lowercase\n",
    "df['Sex'] = df['Sex'].replace({'male': 'male', 'female': 'female'})  # just in case"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "b6da7e18-0aa7-4e3b-9026-c939ab457d9d",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['male', 'female'], dtype=object)"
      ]
     },
     "execution_count": 19,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['Sex'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "36481923-3959-4524-9ef7-f686f13f17db",
   "metadata": {},
   "source": [
    "### removing duplicate"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "fee986e6-602b-45da-abaf-92793c07983a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Number of duplicate rows: 123\n"
     ]
    }
   ],
   "source": [
    "duplicates = df.duplicated().sum()\n",
    "print(f\"Number of duplicate rows: {duplicates}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "7f65a1df-c706-4892-9c9a-7423845fe220",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = df.drop_duplicates()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "71289c6b-a7e3-47b2-b8db-f2abbfb2ecb1",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.to_csv(\"train_cleaned.csv\", index=False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "33ad22e8-022d-43ff-a2ed-2164e03640a0",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
