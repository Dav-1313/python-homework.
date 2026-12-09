import csv
from datetime import datetime

import matplotlib.pyplot as plt


#Читаем из файла даты и значения нужных столбцов
#Номера столбцов ищем по заголовкам, потому что в разных файлах они стоят на разных местах
#(в Ситке TMAX - столбец 5, а в Долине Смерти - 4)
def read_data(filename, columns):
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)

        date_index = header_row.index('DATE')
        name_index = header_row.index('NAME')
        indexes = [header_row.index(column) for column in columns]

        dates = []
        values = [[] for column in columns]
        place = ''
        for row in reader:
            place = row[name_index]
            current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
            #Если в строке не хватает данных, пропускаем этот день
            try:
                row_values = [float(row[i]) for i in indexes]
            except ValueError:
                print(f"Missing data for {current_date}")
            else:
                dates.append(current_date)
                for i in range(len(columns)):
                    values[i].append(row_values[i])

    return dates, values, place


#Упражнение 16.1. Осадки в Ситке и в Долине Смерти
for filename in ['data/sitka_weather_2018_simple.csv', 'data/death_valley_2018_simple.csv']:
    dates, values, place = read_data(filename, ['PRCP'])
    prcps = values[0]

    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(dates, prcps, c='blue')

    ax.set_title(f"Daily precipitation - 2018\n{place}", fontsize=16)
    ax.set_xlabel('', fontsize=16)
    fig.autofmt_xdate()
    ax.set_ylabel("Precipitation (in)", fontsize=16)
    ax.tick_params(axis='both', which='major', labelsize=12)

    #Общее количество осадков за год
    print(f"{place}: за 2018 год выпало {round(sum(prcps), 2)} дюймов осадков")

    plt.show()


#Строим график максимальных и минимальных температур с одинаковой шкалой по оси y
def plot_highs_lows(filename):
    dates, values, place = read_data(filename, ['TMAX', 'TMIN'])
    highs, lows = values

    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(dates, highs, c='red', alpha=0.5)
    ax.plot(dates, lows, c='blue', alpha=0.5)
    ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

    ax.set_title(f"Daily high and low temperatures - 2018\n{place}", fontsize=16)
    ax.set_xlabel('', fontsize=16)
    fig.autofmt_xdate()
    ax.set_ylabel("Temperature (F)", fontsize=16)
    ax.tick_params(axis='both', which='major', labelsize=12)

    #16.2. Одинаковый масштаб по оси y для всех мест: от 10 до 130 градусов по Фаренгейту
    ax.set_ylim(10, 130)

    plt.show()

    #Средняя температура за год, чтобы сравнивать места между собой
    average = (sum(highs) + sum(lows)) / (len(highs) + len(lows))
    print(f"{place}: средняя температура {round(average, 1)} F, "
          f"разброс от {min(lows)} до {max(highs)} F")
    return average


#Упражнение 16.2. Сравнение Ситки с Долиной Смерти
sitka_average = plot_highs_lows('data/sitka_weather_2018_simple.csv')
death_valley_average = plot_highs_lows('data/death_valley_2018_simple.csv')


#Упражнение 16.3. Сан-Франциско
#Данные скачаны с сайта NOAA и сохранены в папку data
try:
    sf_average = plot_highs_lows('data/san_francisco_2018_simple.csv')
except FileNotFoundError:
    print("Файл data/san_francisco_2018_simple.csv не найден")
else:
    #Сравниваем среднюю температуру Сан-Франциско с двумя другими местами
    if abs(sf_average - sitka_average) < abs(sf_average - death_valley_average):
        print("Температура в Сан-Франциско ближе к Ситке")
    else:
        print("Температура в Сан-Франциско ближе к Долине Смерти")
