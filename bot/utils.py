# bot/utils.py

import pandas as pd
import os
from typing import Dict, Any

# Название колонки, которая будет анализироваться. В моем тестовом файле это "Сумма_Продажи"
COLUMN_TO_ANALYZE = 'Сумма_Продажи'

# Функция для анализа данных
def analyze_csv_data(file_path: str) -> Dict[str, Any]:
    """
    Читает CSV файл, выполняет анализ продаж и возвращает основные метрики.
    
    Args:
        file_path: Путь к загруженному CSV-файлу.

    Returns:
        Словарь с метриками: среднее, медиана, минимум, максимум.
    """
    
    # Создаем словарь для хранения результатов.
    # Если что-то пойдет не так, вернем "Ошибка"
    results = {
        'Среднее': 'Ошибка',
        'Медиана': 'Ошибка',
        'Минимум': 'Ошибка',
        'Максимум': 'Ошибка',
        'Всего_записей': 0
    }
    
    try:
        # 1. Чтение файла с помощью Pandas (pd)
        df = pd.read_csv(file_path)
        
        # 2. Проверка наличия нужной колонки
        if COLUMN_TO_ANALYZE not in df.columns:
            # Если нужной колонки нет, выводим ошибку и останавливаемся
            results['Ошибка'] = f"Файл не содержит колонку '{COLUMN_TO_ANALYZE}'. Проверьте структуру файла."
            return results

        # 3. Подготовка данных: преобразуем колонку в числовой формат
        # errors='coerce' заменяет все нечисловые значения на NaN
        df[COLUMN_TO_ANALYZE] = pd.to_numeric(df[COLUMN_TO_ANALYZE], errors='coerce')
        
        # Удаляем строки, где значение в колонке NaN, чтобы они не мешали расчетам.
        data_series = df[COLUMN_TO_ANALYZE].dropna()

        # 4. Проверка, остались ли данные для анализа
        if data_series.empty:
            results['Ошибка'] = "В колонке для анализа не осталось числовых данных."
            return results

        # 5. Расчет метрик
        results['Среднее'] = data_series.mean()    # Среднее арифметическое 
        results['Медиана'] = data_series.median()  # Медиана 
        results['Минимум'] = data_series.min()     # Минимальное значение
        results['Максимум'] = data_series.max()    # Максимальное значение
        results['Всего_записей'] = len(data_series) # Количество записей для анализа
        
        # Удаляем поле 'Ошибка', так как все прошло успешно
        if 'Ошибка' in results:
            del results['Ошибка']
            
    except Exception as e:
        # Если произошла любая другая ошибка (например, файл не CSV), записываем ее.
        results['Ошибка'] = f"Неизвестная ошибка при чтении файла: {e}"
        
    finally:
        # После анализа удаляем файл с диска, чтобы они не дублировались и не засоряли память.
        if os.path.exists(file_path):
            os.remove(file_path)
        
    return results

# Тест функции с нашим примером 
if __name__ == '__main__':
    # Файл sales.csv находится на один уровень выше, в data/examples
    # print(analyze_csv_data('../../data/examples/sales.csv')) 
    pass