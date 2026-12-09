import csv
import json

from plotly.graph_objs import Scattergeo, Layout
from plotly import offline


#Упражнения 16.6, 16.7 и 16.8
#Функция строит карту землетрясений по файлу filename и сохраняет ее в html_name
def make_eq_map(filename, html_name):
    with open(filename, encoding='utf-8') as f:
        all_eq_data = json.load(f)

    all_eq_dicts = all_eq_data['features']

    #16.6. Рефакторинг: без временных переменных, тело цикла - четыре строки
    mags, lons, lats, hover_texts = [], [], [], []
    for eq_dict in all_eq_dicts:
        mags.append(eq_dict['properties']['mag'])
        lons.append(eq_dict['geometry']['coordinates'][0])
        lats.append(eq_dict['geometry']['coordinates'][1])
        hover_texts.append(eq_dict['properties']['title'])

    #16.7. Автоматизированный заголовок: берем его из метаданных файла
    title = all_eq_data['metadata']['title']

    #Нанесение данных на карту
    data = [{
        'type': 'scattergeo',
        'lon': lons,
        'lat': lats,
        'text': hover_texts,
        'marker': {
            'size': [5*mag for mag in mags],
            'color': mags,
            'colorscale': 'Viridis',
            'reversescale': True,
            'colorbar': {'title': 'Magnitude'},
        },
    }]
    my_layout = Layout(title=title)

    fig = {'data': data, 'layout': my_layout}
    offline.plot(fig, filename=html_name)


#16.6 и 16.7: карта землетрясений за 30 дней из ресурсов книги
make_eq_map('data/eq_data_30_day_m1.json', 'global_earthquakes.html')

#16.8. Недавние землетрясения: файл скачан с сайта USGS
#(раздел Past 7 Days, M2.5+ Earthquakes) и сохранен в папку data
make_eq_map('data/2.5_week.geojson', 'recent_earthquakes.html')


#Упражнение 16.9. Пожары
filename = 'data/world_fires_1_day.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    #Широта - столбец 0, долгота - 1, яркость (сила пожара) - 2, дата - 5
    lats, lons, brightnesses, hover_texts = [], [], [], []
    for row in reader:
        lats.append(float(row[0]))
        lons.append(float(row[1]))
        brightnesses.append(float(row[2]))
        hover_texts.append(f"Дата: {row[5]}, яркость: {row[2]}")

#Размер и цвет точки зависят от яркости пожара
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [b / 40 for b in brightnesses],
        'color': brightnesses,
        'colorscale': 'YlOrRd',
        #Шкала начинается с 250, чтобы слабые пожары (около 300) не были белыми и не сливались с картой
        'cmin': 250,
        'cmax': max(brightnesses),
        'colorbar': {'title': 'Brightness'},
    },
}]
my_layout = Layout(title='Пожары в мире за сутки')

fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='global_fires.html')
