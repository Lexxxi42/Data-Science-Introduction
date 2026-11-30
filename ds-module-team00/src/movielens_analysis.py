#!/usr/bin/env python3
import re, os, sys
from datetime import datetime
from collections import defaultdict
from collections import Counter
import pytest
from bs4 import BeautifulSoup
import requests



'''
класс ProcessFile базовый наследуемый класс
'''
class ProcessFile:
    def __init__(self, path_to_the_file, max_rows=None):
        self.file = path_to_the_file
        if not os.path.exists(self.file):
            print(f"Ошибка: Файл {self.file} не найден")
            sys.exit(1)
        if not os.path.isfile(self.file):
            print(f"Ошибка: {self.file} не является файлом")
            sys.exit(1)
        try:
            with open(self.file, 'r', encoding='utf-8') as file:
                next(file)
                if max_rows is None:
                    self.read_file = [line.strip() for line in file]
                else:
                    self.read_file = []
                    for _ in range(max_rows):
                        line = file.readline()
                        if not line: break
                        self.read_file.append(line.strip())
                        
        except Exception as e:
            print(f"Ошибка чтения файла {self.file}: {str(e)}")
            sys.exit(1)

#   Генерация словарей
    def generate_dict(self, kind, field, field2 = 'rating'):
        if kind == 'int': 
            dictionary = defaultdict(int)
            for key in self.read_table(field):
                if field == 'movieID':
                    key = self.movie_data.get(key, f"Unknown Movie: id({key})")
                    dictionary[key] += 1
                else: dictionary[key] += 1
        elif kind == 'list': 
            dictionary = defaultdict(list)
            for key, value in self.read_table(field, field2):
                if field == 'movieID':
                    key = self.movie_data.get(key, f"Unknown Movie: id({key})")
                    dictionary[key].append(value)
                else: dictionary[key].append(value)
        return dictionary

#   Возвращает данные из файла
    def read_table(self, *fields):
        for line in self.read_file:
            if res := self.parse_data(line):
                if not fields: yield res
                elif len(fields) == 1: yield res[fields[0]]
                else: yield tuple(res[field] for field in fields)
        
#   Сортировака словарей с выбором выходных данный (словарь, список)
    def sort_dict(self, dictionary, x, reverse, back = 'dictionary'):
        sorted_dict = sorted(dictionary.items(), key=lambda item: item[x], reverse = reverse)
        return sorted_dict if back == 'list' else dict(sorted_dict)

#   Формулы рассчета среднего и меданного значений
    def metric(self, metric_value, dictionary, metric):
        for key, rating in dictionary.items():
            if metric == 'average':
                average = sum(rating) / len(rating)
                metric_value[key] = round(average, 2)

            elif metric == 'median':
                rating = sorted(rating)
                n = len(rating)
                if n % 2:
                    metric_value[key] = rating[n//2]
                else:
                    metric_value[key] = (rating[n//2] + rating[n//2 - 1]) / 2

#   Формула рссчета дисперсии
    def variance(self, dictionary, result, average):
        for movie_id, ratings in dictionary.items():
            var = sum((rating - average[movie_id])**2 for rating in ratings)
            result[movie_id] = round(var / len(ratings), 2)
'''
класс Ratings анализирует файл ratings
'''
class Ratings(ProcessFile):
    TABLE_PATTERN = re.compile(r'^(\d+),\s*(\d+),\s*(\d{0,5}.{0,5}),\s*(\d+)$')

    def __init__(self, path_to_the_file, max_rows=None):
        super().__init__(path_to_the_file, max_rows)
        self.movie_data = {int(movie['movieID']): movie['title'] for movie in Movies('ml-latest-small/movies.csv').read_table()}
        self.movie_data_rating = {int(movie['movieID']): movie['genres'] for movie in Movies('ml-latest-small/movies.csv').read_table()}

#   Парсит данные из файла
    def parse_data(self, line):
        table = self.TABLE_PATTERN.search(line)
        if table:
            return {
                'userID': int(table.group(1)),
                'movieID': int(table.group(2)),
                'rating': float(table.group(3)),
                'timestamp': int(table.group(4))
            }
#   Возвращает словарь где ключи - года, значения - их количество
    def dist_by_year(self):
        dictionary = defaultdict(int)
        for timestamp in self.read_table('timestamp'):
            date = datetime.fromtimestamp(timestamp)
            dictionary[date.year] += 1
        return self.sort_dict(dictionary, 1, False, 'dictionary')
        
#   Возвращает словарь где ключи - значения рейтингов, значения - их количество
    def dist_by_rating(self):
        dictionary = self.generate_dict('int', 'rating')
        return self.sort_dict(dictionary, 1, False, 'dictionary')

#   Возвращает словарь где ключи - названия фильмов, значения - количество рейтингов к ним
    def top_by_num_of_ratings(self, n = None):
        dictionary = self.generate_dict('int', 'movieID')
        return dict(self.sort_dict(dictionary, 1, True, 'list')[:n])

#   Возвращает словарь где ключи - названия фильмов, значения - средняя одценка рейтингов или их медиана
    def top_by_ratings(self, metric = 'average', n = None):
        all_rating = self.generate_dict('list', 'movieID')
        metric_value = {}
        self.metric(metric_value, all_rating, metric)
        return dict(self.sort_dict(metric_value, 1, True, 'list')[:n])

#   Возвращает словарь где ключи - названия фильмов, значения - дисперсия рейтингов
    def top_controversial(self, n = None):
        all_rating = self.generate_dict('list', 'movieID')
        average = {}
        self.metric(average, all_rating, 'average')
        variation = {}
        self.variance(all_rating, variation, average)
        return dict(self.sort_dict(variation, 1, True, 'list')[:n])

#   Bonus part: выводит среднийй рейтинг жанров
    def genres_variance(self, metric = 'average'):
        dictionary = defaultdict(list)
        result = {}
        for movie, rating in self.read_table('movieID', 'rating'):
            if movie in self.movie_data_rating:
                for genres in self.movie_data_rating[movie]:
                    dictionary[genres].append(rating)
        self.metric(result, dictionary, 'average')
        return self.sort_dict(result, 1, True, 'dictionary ')
'''
класс Movies анализирует файл movies
'''
class Movies(ProcessFile):
    YEAR_PATTERN = re.compile(r'\((\d{4})\)')
    YEAR_RANGE_PATTERN = re.compile(r'\((\d{4})\D(\d{4})\)')
    TABLE_PATTERN = re.compile(r'^(\d+),\s*(".*"|.*?),\s*(.*)$')

    def __init__(self, path_to_the_file, max_rows=None):
        super().__init__(path_to_the_file, max_rows)
        
#   Bозвращает найденные паттерны
    def get_year_of_film(self, part):
        single_year = self.YEAR_PATTERN.search(part)
        double_year = self.YEAR_RANGE_PATTERN.search(part)
        
        if single_year:
            return [int(single_year.group(1))]
        elif double_year :
            return [int(double_year.group(1)), int(double_year.group(2))]

#   Парсит данные из файла
    def parse_data(self, line):
        table = self.TABLE_PATTERN.search(line)
        if table: return {
            'movieID': table.group(1),
            'title': table.group(2),
            'genres': table.group(3).strip('()').split('|')
        }

#   Bозвращает словарь, где ключи - это года, а значения - количество выпущенных фильмов
    def dist_by_release(self):     
        dictionary = defaultdict(int)
        for title in self.read_table('title'):
            if years := self.get_year_of_film(title):
                for i in years:
                    dictionary[i] += 1
        return self.sort_dict(dictionary, 1, True, 'dictionary')

#   Bозвращает словарь, где ключи - это жанры, а значения - их количество
    def dist_by_genres(self):
        dictionary = defaultdict(int)
        for line in self.read_table('genres'):            
            for genre in line:
                dictionary[genre] += 1
        return self.sort_dict(dictionary, 1, True, 'dictionary')

#   Bозвращает словарь, где ключи - это фильмы, а значения - количество жанров
    def most_genres(self, n = None):
        dictionary = defaultdict(int)
        for title, genres in self.read_table('title', 'genres'):
            dictionary[title] = len(genres)
        return dict(self.sort_dict(dictionary, 1, True, 'list')[:n])

def max_value(target, use_bar=True):
    if not target: return "Нет данных для отображения"
    try:
        max_val = max(target.values())
        max_key_len = max(len(str(key)) for key in target.keys())
        
        result = []
        for key, value in target.items():
            if use_bar:
                bar = '■' * int(100 * (value / max_val))
                result.append(f"{key:>{max_key_len}}: {value:<10} {bar}")
            else:
                result.append(f"{key}: {value}")
        
        return '\n'.join(result)
    except Exception as e:
        return f"Ошибка форматирования: {str(e)}"
'''
класс Usres анализирует файл ratings
'''
class Users(Movies):
    def __init__(self, path_to_the_file, ratings_path=None):
        super().__init__(path_to_the_file)
        self.ratings = Ratings(ratings_path if ratings_path else 'ml-latest-small/ratings.csv')
        self.movie = {int(movie['movieID']): movie['genres'] for movie in Movies('ml-latest-small/movies.csv').read_table()}

#   Bозвращает словарь, где ключи - это пользователи, а значения - количество поставленных оценок
    def users_rating(self, n = None):
        dictionary = self.ratings.generate_dict('int', 'userID')
        return dict(self.ratings.sort_dict(dictionary, 1, True, 'list')[:n])

#   Bозвращает словарь, где ключи - это пользователи, а значения - их медианная или средняя оценка
    def users_variance(self, metric = 'average', n = None):
        dictionary = self.ratings.generate_dict('list', 'userID')
        metric_value = {}
        self.ratings.metric(metric_value, dictionary, metric)
        return dict(self.ratings.sort_dict(metric_value, 1, True, 'list')[:n])

#   Bозвращает словарь, где ключи - это пользователи, а значения - дисперсия их оценок
    def users_controversial(self, n = None):
        dictionary = self.ratings.generate_dict('list', 'userID')
        average = {}
        self.ratings.metric(average, dictionary, 'average')
        variation = {}
        self.ratings.variance(dictionary, variation, average)
        return dict(self.ratings.sort_dict(variation, 1, True, 'list')[:n])

#   Bonus part: выводит топ наиболее просматриваемых жанров у топа пользователей
    def users_top_genres(self, users = None, n = None):
        dictionary = self.ratings.generate_dict('list', 'userID', 'movieID')
        result = []
        for user, movieID in dictionary.items():
            genres = []
            
            for i in movieID:
                if i in self.movie:
                    genres.extend(self.movie[i])

            genres_count = max_value(dict(Counter(genres).most_common(n)))
            result.append(f'{user}:\n{genres_count}\n')
        return '\n'.join(result[:users])
    

"""
Класс Links анализирует файл links.csv
"""
class Links:
    def __init__(self, path_to_the_file,parsing_number):
        self.directors = []
        self.info_films = []
        self.file = path_to_the_file
        self.parsing_number = parsing_number #сделал, чтобы не парсить всю тысячу строк- весь файл. Сами выбираем сколько хотим строк парсить
        for i in self.open_file():
            result = self.parse_links(i[1],i[0])
            self.directors.append(result[1])
            self.info_films.append(result)

            
    def open_file(self,file=None): #открываем файл и возвращаем столько строк, сколько задали выше
        if file is None:
            file = self.file
        if os.path.exists(file):
            lines = []
            with open(file,'r') as file:
                for line in file:
                    line = line.strip()
                    line = line.split(',')
                    if line != ['']:
                        lines.append(line)
                    
        return lines[1:self.parsing_number+1] 

    def parse_links(self,imdb_id,movie_id): #этот метод по movieid получает name и по imdbid парсит html и получает:
        #name_film,director,budget,cum_w_gross,runtime
        movies_file = 'ml-latest-small/movies.csv'
        if not os.path.exists(movies_file):
            print(f"Ошибка: Файл 'ml-latest-small/movies.csv' не найден")
            sys.exit(1)
        data = self.open_file(movies_file)
        url = f"http://www.imdb.com/title/tt{imdb_id}/"
        headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.102 Safari/537.36'}
        try:
            response = requests.get(url,headers=headers)
            bs = BeautifulSoup(response.text,features="lxml")
            for line in data:
                if movie_id == line[0]:
                    name_film = line[1]
            director_temp = bs.find('span', 'ipc-metadata-list-item__label ipc-btn--not-interactable')
            director = director_temp.next_sibling.text

            budget_temp = bs.find_all('span','ipc-metadata-list-item__label ipc-btn--not-interactable')
            budget = [i for i in budget_temp if 'Budget' in str(i)]
            if budget != []:
                budget = budget[0].next_sibling.text
            else:
                budget = 'not specified!'
            if '(estimated)' in budget:
                budget = budget.replace(' (estimated)','')

            cum_w_gross_temp = bs.find_all('span','ipc-metadata-list-item__label ipc-btn--not-interactable')
            cum_w_gross = [i for i in cum_w_gross_temp if 'Gross wo' in str(i)]#это нужно, потому что не везде определённое число полей и 
            #мы не можем чётко определить. Поэтому сначала ищем gross worldwide, а потом число
            if cum_w_gross != []:
                cum_w_gross = cum_w_gross[0].next_sibling.text
            else:
                cum_w_gross = 'not specified!'

            runtime_temp = bs.find_all('span','ipc-metadata-list-item__label ipc-btn--not-interactable')
            runtime = [i for i in runtime_temp if 'Runtime' in str(i)]
            if runtime != []:
                runtime = runtime[0].next_sibling.text
            else:
                runtime = 'not specified!'
            return name_film,director,url,budget,cum_w_gross,runtime
        except AttributeError: #обработка случая, когда у нас даётся неверный айди
            print('Your id is incorrect!!! Try again with correct id!') 
        
    

    
    def get_imdb(self,list_of_movies, list_of_fields):
        """
        The method returns a list of lists [movieId, field1, field2, field3, ...] for the list of movies given as the argument (movieId).
        For example, [movieId, Director, Budget, Cumulative Worldwide Gross, Runtime].
        The values should be parsed from the IMDB webpages of the movies.
        Sort it by movieId descendingly.
        """
        imdb_info = []
        for movie in list_of_movies:
            result_list = []
            result_list.append(movie)
            parse_info = self.parse_links(movie,"1")
            if 'Director' in list_of_fields:
                result_list.append(parse_info[1])
            if 'Url' in list_of_fields:
                result_list.append(parse_info[2])
            if 'Budget' in list_of_fields:
                result_list.append(parse_info[3])
            if 'Cumulative Worldwide Gross' in list_of_fields:
                result_list.append(parse_info[4])
            if 'Runtime' in list_of_fields:
                result_list.append(parse_info[5])
            imdb_info.append(result_list)
        imdb_info= [i for i in sorted(imdb_info, key=lambda item: item[0],reverse=True)]
        
        
        return imdb_info
        
    def top_directors(self, n):
        """
        The method returns a dict with top-n directors where the keys are directors and 
        the values are numbers of movies created by them. Sort it by numbers descendingly.
        """
        directors = {}
        for director in self.directors:
            directors[director] = self.directors.count(director)
        directors = {k: v for k, v in sorted(directors.items(), key=lambda item: item[1],reverse=True)}
        directors = {k: directors[k] for k in list(directors)[:n]}
        return directors
        
    def most_expensive(self, n):
        """
        The method returns a dict with top-n movies where the keys are movie titles and
        the values are their budgets. Sort it by budgets descendingly.
        """
        budgets = {}
        for i in self.info_films:
            if i[3][0]=="£":
                budgets[i[0]] = "$" + i[3][1:]
            elif i[3] != 'not specified!':
                budgets[i[0]] = i[3]
            elif i[3] == 'not specified!':
                budgets[i[0]] = "$0"
        budgets = {k: v for k, v in sorted(budgets.items(), key=lambda item: item[1],reverse=True)}
        budgets = {k: budgets[k] for k in list(budgets)[:n]}
        return budgets
        
    def most_profitable(self, n):
        """
        The method returns a dict with top-n movies where the keys are movie titles and
        the values are the difference between cumulative worldwide gross and budget.
        Sort it by the difference descendingly.
        """
        profits = {}
        for i in self.info_films:
            budget = i[3]
            cum_w_gross = i[4]
            budget = budget.replace(',',"")
            cum_w_gross = cum_w_gross.replace(',',"")
            # if budget[1:] !='ot specified!':
            profits[i[0]] = int(cum_w_gross[1:])-int(budget[1:]) if budget[1:] !='ot specified!' else 0
        profits = {k: v for k, v in sorted(profits.items(), key=lambda item: item[1],reverse=True)}
        profits = {k: profits[k] for k in list(profits)[:n]}
        
        return profits
    
    def longest(self, n):
        """
        The method returns a dict with top-n movies where the keys are movie titles and
        the values are their runtime. If there are more than one version – choose any.
        Sort it by runtime descendingly.
        """
        runtimes = {}
        for i in self.info_films:
            runtime = i[5]
            runtime = runtime.replace('hour ','') 
            runtime = runtime.replace('hours ','') 
            runtime = runtime.replace(' minutes','') 
            hours = runtime.split(' ')[0]
            minutes = runtime.split(' ')[1]
            if i[0] not in runtimes.keys(): # If there are more than one version – choose any.
                runtimes[i[0]] = int(hours)*60+int(minutes)
        runtimes = {k: v for k, v in sorted(runtimes.items(), key=lambda item: item[1],reverse=True)}
        runtimes = {k: runtimes[k] for k in list(runtimes)[:n]}

        return runtimes
        
    def top_cost_per_minute(self, n):
        """
        The method returns a dict with top-n movies where the keys are movie titles and
        the values are the budgets divided by their runtime. The budgets can be in different currencies – do not pay attention to it. 
        The values should be rounded to 2 decimals. Sort it by the division descendingly.
        """
        costs = {}
        for i in self.info_films:
            budget = i[3][1:] if i[3][1:] != 'ot specified!' else 'not specified!'
            budget = budget.replace(',',"")

            runtime = i[5]
            runtime = runtime.replace('hour ','') 
            runtime = runtime.replace('hours ','') 
            runtime = runtime.replace(' minutes','') 
            hours = runtime.split(' ')[0]
            minutes = runtime.split(' ')[1]
            minutes = int(hours)*60+int(minutes)
            cost_per_time = int(budget)/minutes if budget != 'not specified!' else 0
            cost_per_time = round(cost_per_time,2) 
            costs[i[0]] = cost_per_time
        
        costs = {k: v for k, v in sorted(costs.items(), key=lambda item: item[1],reverse=True)}
        costs = {k: costs[k] for k in list(costs)[:n]} 
        return costs

    #bonus_part
    def most_profitable_directors(self,n):
        """
        The method returns a dict with top-n directors where the keys are directors and 
        the values are gross worlwide. Sorted by numbers descendingly.
        """
        profitable_directors = {}
        for info in self.info_films:
            cum_w_gross = info[4]
            cum_w_gross = cum_w_gross.replace(",","")
            profitable_directors[info[1]] = int(cum_w_gross[1:])
        profitable_directors = {k: v for k, v in sorted(profitable_directors.items(), key=lambda item: item[1],reverse=True)}
        profitable_directors = {k: profitable_directors[k] for k in list(profitable_directors)[:n]}
        return profitable_directors


"""
Класс tags анализирует данные из tags.csv
"""
class Tags:
    def __init__(self, path_to_the_file):
        self.file = path_to_the_file
        if os.path.exists(self.file):
            self.lines = []
            with open(self.file,'r') as file:
                for line in file:
                    line = line.strip()
                    line = line.split(',')
                    if line != ['']:
                        self.lines.append(line)


    

    def most_words(self, n):
        """
        The method returns top-n tags with most words inside. It is a dict 
        where the keys are tags and the values are the number of words inside the tag.
        Drop the duplicates. Sort it by numbers descendingly.
        """
        tags_numbers_dict = {}

        for line in self.lines:
            tags = line[2]
            num_words = len(tags.split(' '))
            if tags.lower() not in tags_numbers_dict:#удаляем дубликаты
                tags_numbers_dict[tags.lower()] = num_words
            tags_numbers_dict = {k: v for k, v in sorted(tags_numbers_dict.items(), key=lambda item: item[1],reverse=True)}
            

        big_tags = {k: tags_numbers_dict[k] for k in list(tags_numbers_dict)[:n]}
        return big_tags
        

    def longest(self, n):
        """
        The method returns top-n longest tags in terms of the number of characters.
        It is a list of the tags. Drop the duplicates. Sort it by numbers descendingly.
        """
        tags_characters = {}
        for line in self.lines:
            tags = line[2]
            num_characters= len(tags)
            if tags.lower() not in tags_characters:#удаляем дубликаты
                tags_characters[tags.lower()] = num_characters
        tags_characters = {k: v for k, v in sorted(tags_characters.items(), key=lambda item: item[1],reverse=True)}    
        big_tags = [k for k in list(tags_characters)[:n]]
        return big_tags




    def most_words_and_longest(self, n):
        """
        The method returns the intersection between top-n tags with most words inside and 
        top-n longest tags in terms of the number of characters.
        Drop the duplicates. It is a list of the tags.
        """
        big_tags = []
        most_words = [k for k in list(self.most_words(n))]
        long_characters = self.longest(n)
        for i,j in zip(most_words,long_characters):
            if i == j:
                big_tags.append(i)
        return big_tags

                
        
    def most_popular(self, n):
        """
        The method returns the most popular tags. 
        It is a dict where the keys are tags and the values are the counts.
        Drop the duplicates. Sort it by counts descendingly.
        """
        tags = []
        for line in self.lines:
            tag = line[2]
            tags.append(tag.lower())#считаем, например Mafia и mafia вместе (или marvel и Marvel)
                        
        popular_tags = {k:tags.count(k) for k in tags}
        popular_tags = {k: v for k, v in sorted(popular_tags.items(), key=lambda item: item[1],reverse=True)} 
        popular_tags = {k: popular_tags[k] for k in list(popular_tags)[:n]} 
        return popular_tags

                
    def tags_with(self, word):
        """
        The method returns all unique tags that include the word given as the argument.
        Drop the duplicates. It is a list of the tags. Sort it by tag names alphabetically.
        """
        tags = []
        for line in self.lines:
            tag = line[2]
            tag = tag.lower()
            if word in tag:
                tags.append(tag)
        tags_with_word = list(set(tags))
        tags_with_word.sort()
        return tags_with_word  


    #bonus_part
    def user_review(self, user_id):
        """
        The method returns all unique tags that write user. 
        Method takes userid list and return dict where key is userid and values are tags for every user.
        """
        result_dict = {}
        for user in user_id:
            result_dict[user] = []
        for line in self.lines:
            if line[0] in user_id:
                tag = line[2]
                tag = tag.lower()
                result_dict[line[0]].append(tag)
        result_dict = {k: v for k, v in sorted(result_dict.items(), key=lambda item: int(item[0]))}                
        
        return result_dict              
'''
класс Test тестирует функции по:
1) тип возвращаемого значения методов должен быть словарь
2) словари отсортированы в порядке убывания или возрастания
3) ключи и значения имеют правильный тип (значения - int, ключи - int, float, str)
'''
class Test():
    @pytest.fixture
    def movies(self): return Movies('ml-latest-small/movies.csv')

    @pytest.fixture
    def ratings(self): return Ratings('ml-latest-small/ratings.csv')

    @pytest.fixture
    def users(self): return Users('ml-latest-small/ratings.csv')

    @pytest.fixture
    def links(self): return Links('ml-latest-small/links.csv',5)

    @pytest.fixture
    def tags(self): return Tags('ml-latest-small/tags.csv')

    @pytest.mark.parametrize("fixture_name, method, type_is", [
        ('movies', lambda m: m.dist_by_genres(), dict),
        ('movies', lambda m: m.dist_by_release(), dict),
        ('movies', lambda m: m.most_genres(10), dict),
        ('ratings', lambda r: r.dist_by_year(), dict),
        ('ratings', lambda r: r.dist_by_rating(), dict),
        ('ratings', lambda r: r.top_by_num_of_ratings(50), dict),
        ('ratings', lambda r: r.top_by_ratings('median'), dict),
        ('ratings', lambda r: r.top_controversial(), dict),
        ('ratings', lambda r: r.genres_variance(), dict),
        ('users', lambda u: u.users_rating(), dict),
        ('users', lambda u: u.users_variance(), dict),
        ('users', lambda u: u.users_controversial(), dict),
        ('links', lambda l: l.top_directors(5), dict),
        ('links', lambda l: l.most_expensive(5), dict),
        ('links', lambda l: l.most_profitable(5), dict),
        ('links', lambda l: l.longest(5), dict),
        ('links', lambda l: l.top_cost_per_minute(5), dict),
        ('links', lambda l: l.most_profitable_directors(3), dict),
        ('links', lambda l: l.get_imdb(["0114709",'0113497',"0114885","0114168","0112749"],["Director", "Budget"]), list),
        ('tags', lambda t: t.most_words(3), dict),
        ('tags', lambda t: t.user_review(["2","18"]), dict),
        ('tags', lambda t: t.longest(5), list),
        ('tags', lambda t: t.most_words_and_longest(5), list),
        ('tags', lambda t: t.tags_with("polit"), list),
    ])

    def test_type_of_methods(self, request, fixture_name, method, type_is):
        obj = request.getfixturevalue(fixture_name)
        assert isinstance(method(obj), type_is), f'{method(obj)} is not dict is {type(method(obj)).__name__}'

    @pytest.mark.parametrize("fixture_name, method, sorting", [
        ('movies', lambda m: m.dist_by_genres(), 'descendingly'),
        ('movies', lambda m: m.dist_by_release(), 'descendingly'),
        ('movies', lambda m: m.most_genres(10), 'descendingly'),
        ('ratings', lambda r: r.dist_by_year(), 'ascendingly'),
        ('ratings', lambda r: r.dist_by_rating(), 'ascendingly'),
        ('ratings', lambda r: r.top_by_num_of_ratings(50), 'descendingly'),
        ('ratings', lambda r: r.top_by_ratings('median'), 'descendingly'),
        ('ratings', lambda r: r.top_controversial(), 'descendingly'),
        ('ratings', lambda r: r.genres_variance(), 'descendingly'),
        ('users', lambda u: u.users_rating(), 'descendingly'),
        ('users', lambda u: u.users_variance(), 'descendingly'),
        ('users', lambda u: u.users_controversial(), 'descendingly'),
        ('links', lambda l: l.top_directors(5),'descendingly'),
        ('links', lambda l: l.most_expensive(5),'descendingly'),
        ('links', lambda l: l.most_profitable(5),'descendingly'),
        ('links', lambda l: l.longest(5),'descendingly'),
        ('links', lambda l: l.top_cost_per_minute(5),'descendingly'),
        ('links', lambda l: l.most_profitable_directors(3),'descendingly'),
        ('tags', lambda t: t.most_words(3),'descendingly'),
    ])

    def test_is_sorted_dict(self, request, fixture_name, method, sorting):
        obj = request.getfixturevalue(fixture_name)
        value = list(method(obj).values())
        if sorting == 'ascendingly':
            assert len(value) > 0, 'Нет значений'
            assert all(value[i] <= value[i+1] for i in range(len(value)-1)), 'Отсортировано не по возрастанию'
        else:
            assert len(value) > 0, 'Нет значений'
            assert all(value[i] >= value[i+1] for i in range(len(value)-1)), 'Отсортировано не по убыванию'

    @pytest.mark.parametrize("fixture_name, method", [
        ('movies', lambda m: m.dist_by_release()),
        ('ratings', lambda r: r.dist_by_year()),
        ('users', lambda u: u.users_rating()),
        ('users', lambda u: u.users_variance()),
        ('users', lambda u: u.users_controversial()),
        ('ratings', lambda r: r.dist_by_rating()),
    ])
    def test_type_int_key(self, fixture_name, method, request):
        obj = request.getfixturevalue(fixture_name)
        dictionary = method(obj)
        
        for key in dictionary.keys():
            assert isinstance(key, (int, float)), f"Ключ {key} не int и не float, это {type(key).__name__}"

    @pytest.mark.parametrize("fixture_name, method", [
        ('movies', lambda m: m.most_genres(10)),
        ('ratings', lambda r: r.top_by_num_of_ratings(50)),
        ('ratings', lambda r: r.top_by_ratings('median')),
        ('ratings', lambda r: r.top_controversial()),
        ('ratings', lambda r: r.genres_variance()),
        ('movies', lambda m: m.dist_by_genres()),
        ('links', lambda l: l.top_directors(5)),
        ('links', lambda l: l.most_expensive(5)),
        ('links', lambda l: l.most_profitable(5)),
        ('links', lambda l: l.longest(5)),
        ('links', lambda l: l.top_cost_per_minute(5)),
        ('links', lambda l: l.most_profitable_directors(3)),
        ('tags', lambda t: t.most_words(3)),
        ('tags', lambda t: t.user_review(["2","18"]))
    ])
    
    def test_type_str_key(self, request, fixture_name, method):
        obj = request.getfixturevalue(fixture_name)
        dictionary = method(obj)

        for key in dictionary.keys():
            assert isinstance(key, str), f'Ключ {key} не str, это {type(key).__name__}'

    @pytest.mark.parametrize("fixture_name, method", [
        ('movies', lambda m: m.dist_by_genres()),
        ('movies', lambda m: m.dist_by_release()),
        ('movies', lambda m: m.most_genres(10)),
        ('ratings', lambda r: r.dist_by_year()),
        ('ratings', lambda r: r.dist_by_rating()),
        ('ratings', lambda r: r.top_by_num_of_ratings(50)),
        ('ratings', lambda r: r.top_by_ratings('median')),
        ('ratings', lambda r: r.top_controversial()),
        ('ratings', lambda r: r.genres_variance()),
        ('users', lambda u: u.users_rating()),
        ('users', lambda u: u.users_variance()),
        ('users', lambda u: u.users_controversial()),
        ('links', lambda l: l.top_directors(5)),
        ('links', lambda l: l.most_expensive(5)),
        ('links', lambda l: l.most_profitable(5)),
        ('links', lambda l: l.longest(5)),
        ('links', lambda l: l.top_cost_per_minute(5)),
        ('tags', lambda t: t.most_words(3)),
    ])
    def test_type_val(self, request, fixture_name, method):
        obj = request.getfixturevalue(fixture_name)
        dictionary = method(obj)
        for values in dictionary.values():
            assert isinstance(values, (int|float|str)), f"Значение {values} не int, не float и не str, это {type(values).__name__}"
    
    
    @pytest.mark.parametrize("fixture_name, method", [
        ('tags', lambda t: t.user_review(["2","18"]))
    ])

    def test_type_list_key(self,request, fixture_name, method,):
        obj = request.getfixturevalue(fixture_name)
        result = method(obj)
        for key in result.values():
            assert isinstance(key, list), f'{key} is not list is {type(key).__name__}'

    @pytest.mark.parametrize("fixture_name, method", [
        ('tags', lambda t: t.most_words_and_longest(5)),
        ('tags', lambda t: t.longest(5)),
        ('tags', lambda t: t.tags_with("polit"))
    ])

    def test_type_list(self,request, fixture_name, method,):
        obj = request.getfixturevalue(fixture_name)
        result = method(obj)
        assert isinstance(result, list), f'{result} is not list is {type(result).__name__}'

    @pytest.mark.parametrize("fixture_name, method", [
        ('links', lambda l: l.get_imdb(["0114709",'0113497',"0114885","0114168","0112749"],["Director", "Budget","Cumulative Worldwide Gross","Runtime","Name","Url"])),
    ])
    def test_get_imdb(self,request, fixture_name, method,):
        obj = request.getfixturevalue(fixture_name)
        result = method(obj)
        assert isinstance(method(obj), list), f'{method(obj)} is not list is {type(method(obj)).__name__}'#проверка что это список
        expected_sorted = sorted(result, key=lambda item: item[0], reverse=True)
        assert result == expected_sorted, "Result is not sorted correctly by movieId (descending)" #проверка что дата просортирована верно
        for i in method(obj):#(внутри которого списки)
            assert isinstance(i, list), f'{i} is not list is {type(i).__name__}' 
            for j in i:#проверка содержимого списков, что они строки
                assert isinstance(j, str), f'{j} is not str is {type(j).__name__}'

#   BONUS test part
    def test_movie_ratings(self):
        test_csv_movie = 'test_movies.csv'
        test_csv_ratings = 'test_ratings.csv'
        
        with open(test_csv_movie, "w") as f:
            f.write('movieId,title,genres\n')
            f.write('1,Movie1 (1900),Action|Comedy\n')
            f.write('2,"Movie2 (1984)",Comedy|Drama\n')
            f.write('3,Movie3(1900-1905),Action|Drama|Horror\n')

        with open(test_csv_ratings, "w") as f:
            f.write('userId,movieId,rating,timestamp\n')
            f.write('1,1,4.0,964982703\n')
            f.write('1,2,4.0,964981247\n')
            f.write('2,1,4.0,964982703\n')
            f.write('2,2,5.0,964981247\n')
            f.write('2,3,5.0,964982931\n')
            f.write('3,1,3.0,964982703\n')
            f.write('3,2,5.0,964981247\n')
            f.write('3,4,4.0,964982176\n')
            f.write('3,5,5.0,964984041\n')
            f.write('3,6,5.0,964984100\n')
        try:
            movies = Movies(test_csv_movie)
            ratings = Ratings(test_csv_ratings)
            users = Users(test_csv_ratings, test_csv_ratings)
            links = Links("ml-latest-small/links.csv",5)
            tags = Tags("ml-latest-small/tags.csv")

            # Movies
            dist_by_genres = movies.dist_by_genres()
            dist_by_release = movies.dist_by_release()

            expected_genres = {
                "Action": 2,
                "Comedy": 2,
                "Drama": 2,
                "Horror": 1,
            }
            expected_years = {
                1905: 1,
                1984: 1,
                1900: 2,
            }
            assert dist_by_genres == expected_genres
            assert dist_by_release == expected_years

            # Users
            users_variance = users.users_controversial()
            
            expected_users_variance = {
                1: 0.0,
                2: 0.22,
                3: 0.64
            }
            for user_id, expected_var in expected_users_variance.items():
                assert abs(users_variance[user_id] - expected_var) < 0.01, \
                    f"User {user_id}: expected variance {expected_var}, got {users_variance[user_id]}"


            # Ratings
            dist_by_rating = ratings.dist_by_rating()

            expected_ratings = {
                3.0: 1,
                4.0: 4,
                5.0: 5
            }

            assert dist_by_rating == expected_ratings


            #Links

            most_profitable = links.most_profitable(5)

            expected_most_profitable = {'Waiting to Exhale (1995)': 65452156, 'Toy Story (1995)': 364436586,
            'Jumanji (1995)': 197821940,'Grumpier Old Men (1995)': 46518503, 'Father of the Bride Part II (1995)': 46594107}

            assert most_profitable == expected_most_profitable


            #Tags

            tags_with = tags.tags_with("polit")
            expected_tags_with = ['city politics', 'political commentary', 'political right versus left', 'politics']
            assert tags_with == expected_tags_with



        finally:
            import os
            os.remove(test_csv_movie)
            os.remove(test_csv_ratings)
        
if __name__ == '__main__':
    # movies = Movies('ml-latest-small/movies.csv')

    # dist_by_release = movies.dist_by_release()
    # dist_by_genres = movies.dist_by_genres()
    # most_genres = movies.most_genres(10)

    # print(max_value(dist_by_release))
    # print(max_value(dist_by_genres))
    # print(max_value(most_genres, False))

    # ratings = Ratings('ml-latest-small/ratings.csv')

    # dist_by_year = ratings.dist_by_year()
    # dist_by_rating = ratings.dist_by_rating()
    # top_by_num_of_ratings = ratings.top_by_num_of_ratings(10)
    # top_by_ratings = ratings.top_by_ratings('median', 10)
    # top_controversial = ratings.top_controversial(10)
    # genres_variance = ratings.genres_variance()

    # print(max_value(dist_by_year))
    # print(max_value(dist_by_rating))
    # print(max_value(top_by_num_of_ratings))
    # print(max_value(top_by_ratings))
    # print(max_value(top_controversial))
    # print(max_value(genres_variance))

    # users = Users('ml-latest-small/ratings.csv')

    # users_rating = users.users_rating(10)
    # users_variance = users.users_variance(n=10)
    # users_controversial= users.users_controversial(10)
    # users_top_genres = users.users_top_genres(users=10, n=3)

    # print(max_value(users_rating))
    # print(max_value(users_variance))
    # print(max_value(users_controversial))
    # print((users_top_genres))

    # links = Links('ml-latest-small/links.csv',20)#200-около 6 минут, 100-3
    
    
    # print(links.parse_links('0114709',"1"))
    # print(links.top_cost_per_minute(20))
    # print(links.get_imdb(["0114709",'0113497',"0114885","0114168","0112749"],["Director", "Budget","Cumulative Worldwide Gross","Runtime","Name","Url"]))
    # print(links.get_imdb(["0114709",'0113497',"0114885","0114168","0112749"],["Director", "Budget"]))
    # print(links.longest(5))
    # print(links.most_profitable(10))
    # print(links.top_directors(10))
    # print(links.most_profitable_directors(3))

    # tags_object = Tags("ml-latest-small/tags.csv")


    
    # print(tags_object.most_words(5))
    # print(tags_object.longest(5))
    # print(tags_object.most_words_and_longest(5))
    # print(tags_object.most_popular(5))
    # print(tags_object.tags_with("polit"))
    # print(tags_object.user_review(["2","18","21"]))




    pytest.main([__file__])

