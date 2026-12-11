rem https://docs.python.org/3/library/unittest.html
rem python -m unittest  запуск теста (фраймворк)
rem опции
rem -v  детальный отчет
rem -s tests — начать поиск в каталоге tests
rem discover — автоматически найти и запустить тесты

python -m unittest tests/test_selection.py -v
rem python -m unittest tests/test_search.py
rem python -m unittest discover -s tests -v
