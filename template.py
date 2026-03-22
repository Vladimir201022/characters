from jinja2 import Environment, FileSystemLoader, select_autoescape
import random
import os


def main():
    os.makedirs("characters",exist_ok=True)
    card_count = int(input("Сколько карточек вы хотите сделать?: "))
    for number in range(card_count):
        env = Environment(
            loader=FileSystemLoader('.'),
            autoescape=select_autoescape(['html'])
        )
        template = env.get_template('template.html')
        character_name = input("Введите имя вашего персонажа: ")
        races = ["Орк","Эльф","Человек"]
        character_race = int(input("Введите расу вашего персонажа 1-Орк 2-Эльф 3-Человек: "))
        classes = ["Охотник","Маг","Воин"]
        class_character = int(input("Введите класс ващего персонажа 1-Охотник 2-Маг 3-Воин: "))
        clases_base = {
            "Маг":{
                "skills":['Стрела ледяного огня', 'Снятие проклятия', 'Огненный взрыв', 'Обледенение', 'Ледяное копье', 'Конус холода', 'Прилив сил', 'Морозный доспех'],
                "strength":random.randint(1,3),
                "agility":random.randint(1,3),
                "intelligence":15,
                "luck":random.randint(1,3),
                "temper":random.randint(1,3),
                "image":"../images/wizard.png"
            },
            "Воин":{
                "skills":['Блок щитом', 'Казнь', 'Рывок', 'Боевой крик', 'Вихрь', 'Парирование', 'Мощный удар', 'Глубокие раны'],
                "strength":15,
                "agility":random.randint(1,3),
                "intelligence":random.randint(1,3),
                "luck":random.randint(1,3),
                "temper":random.randint(1,3),
                "image":"../images/warrior.png"
            },
            "Охотник":{
                "skills":['Верный выстрел', 'Чародейский выстрел', 'Стенающая стрела', 'Стрелы ветра', 'Призыв питомца', 'Глаз зверя', 'Осветительная ракета', 'Приручение животного'],
                "strength":random.randint(1,3),
                "agility":15,
                "intelligence":random.randint(1,3),
                "luck":random.randint(1,3),
                "temper":random.randint(1,3),
                "image":"../images/archer.png"
            },
            "Ассасин":{
                "skills":['Отравление', 'Взлом замка', 'Подлый трюк', 'Исчезновение', 'Ложный выпад', 'Внезапный удар', 'Ошеломление', 'Спринт'],
                "strength":random.randint(1,3),
                "agility":random.randint(1,3),
                "intelligence":random.randint(1,3),
                "luck":15,
                "temper":random.randint(1,3),
                "image":"../images/assasin.png"
            },
            "Бард":{
                "skills":['Аккорды ветра', 'Аккорды воды', 'Исцеление', 'Соната жизни', 'Пауза', 'Плач сирен', 'Песнь ветра', 'Реквием'],
                "strength":random.randint(1,3),
                "agility":random.randint(1,3),
                "intelligence":random.randint(1,3),
                "luck":random.randint(1,3),
                "temper":15,
                "image":"../images/bard.png"
            }
        }
        skills = clases_base[classes[class_character-1]]["skills"]
        skills_sample = random.sample(skills, 3)
        rendered_page = template.render(
            name = character_name,
            race = races[character_race-1],
            character_class = classes[class_character-1],
            strength = clases_base[classes[class_character-1]]["strength"],
            agility = clases_base[classes[class_character-1]]["agility"],
            intelligence = clases_base[classes[class_character-1]]["intelligence"],
            luck = clases_base[classes[class_character-1]]["luck"],
            temper = clases_base[classes[class_character-1]]["temper"],
            image = clases_base[classes[class_character-1]]["image"],
            first_skill = skills_sample[0],
            second_skill = skills_sample[1],
            third_skill = skills_sample[2]
        )

        with open(f'characters/index{number+1}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)


if __name__ == '__main__':
    main()