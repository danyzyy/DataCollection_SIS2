import pandas as pd

def clean_data(hotel_data):
    df = pd.DataFrame(hotel_data)
    
    # Удалить дубликаты
    df.drop_duplicates(inplace=True)

    # Обработать пропущенные значения
    df.dropna(subset=["name", "price"], inplace=True)
    
    # Нормализация текста
    df["name"] = df["name"].str.strip().str.lower()

    # Преобразование в числовой тип
    df["price"] = df["price"].replace({'\D': ''}, regex=True).astype(float)

    return df

# Пример использования
hotel_data_clean = clean_data(hotel_data)
