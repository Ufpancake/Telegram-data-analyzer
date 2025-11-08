# tests/test_utils.py

import pytest
import pandas as pd
import os
from bot.utils import analyze_csv_data, COLUMN_TO_ANALYZE

# Создаем временный файл с помощью функции fixture
@pytest.fixture
def create_test_csv(tmp_path):
    """Фикстура для создания временного CSV-файла для тестов."""
    
    # tmp_path -  временный файл, созданный pytest
    def _create_csv(data: dict, filename: str = "test.csv"):
        """Внутренняя функция для создания файла."""
        # Создаем таблицу из словаря данных
        df = pd.DataFrame(data)
        # Сохраняем его во временный CSV-файл
        file_path = tmp_path / filename
        df.to_csv(file_path, index=False)
        # Возвращаем путь к этому временному файлу
        return str(file_path)
    
    return _create_csv

# --- ТЕСТ 1: Проверка корректного анализа данных ---
def test_analyze_correct_data(create_test_csv):
    """Тестирование, что функция корректно считает метрики."""
    
    # Данные для теста
    data = {COLUMN_TO_ANALYZE: [10.0, 20.0, 30.0, 40.0, 50.0]}
    file_path = create_test_csv(data) # Создаем файл
    
    # Вызываем функцию анализа
    results = analyze_csv_data(file_path)
    
    # Проверяем, что нет ошибки в результатах
    assert 'Ошибка' not in results
    
    # Проверяем, что все метрики посчитаны правильно (сравнением с ожидаемыми значениями)
    assert results['Всего_записей'] == 5
    # pytest.approx используется для сравнения чисел с плавающей точкой
    assert results['Среднее'] == pytest.approx(30.0) 
    assert results['Медиана'] == pytest.approx(30.0)
    assert results['Минимум'] == pytest.approx(10.0)
    assert results['Максимум'] == pytest.approx(50.0)
    
    # Проверяем, что файл был удален после анализа
    assert not os.path.exists(file_path)

# --- ТЕСТ 2: Проверка ошибки при неправильном имени колонки ---
def test_missing_column_error(create_test_csv):
    """Тестирование обработки ошибки, когда нет нужной колонки."""
    
    data = {'Неправильное_Имя': [1, 2, 3]}
    file_path = create_test_csv(data)
    
    results = analyze_csv_data(file_path)
    
    # Ожидаем, что в результатах будет поле 'Ошибка'
    assert 'Ошибка' in results
    # Ожидаем, что текст ошибки содержит информацию о пропущенной колонке
    assert "не содержит колонку" in results['Ошибка']
    assert not os.path.exists(file_path)

# --- ТЕСТ 3: Проверка обработки нечисловых данных ---
def test_non_numeric_data_handling(create_test_csv):
    """Тестирование обработки нечисловых значений."""
    
    # Здесь одно значение - текст 'error', который должен быть проигнорирован, т.к. должен быть преобразован в NaN и удалён
    data = {COLUMN_TO_ANALYZE: [10.0, 'error', 30.0, 50.0]}
    file_path = create_test_csv(data)
    
    results = analyze_csv_data(file_path)
    
    assert 'Ошибка' not in results
    # Должно быть посчитано только 3 записи (10, 30, 50), 'error' проигнорирован
    assert results['Всего_записей'] == 3
    # Среднее: (10 + 30 + 50) / 3 = 30
    assert results['Среднее'] == pytest.approx(30.0)
    assert not os.path.exists(file_path)