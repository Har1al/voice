import speech_recognition
import os
import random

sr = speech_recognition.Recognizer()
sr.pause_threshold = 0.5

commands_dict = {
    'commands': {
        'greeting': ['привет', 'здарова', 'вечер в хату', 'как дела'],
        'create_task': ['заметка', 'добавить задачу', 'создать задачу'],
        'play_music': ['включить музыку', 'устрой жёсткий рейв']
    }
}


def listen_command():
    try:
        with speech_recognition.Microphone() as mic:
            # sr.adjust_for_ambient_noise(source=mic, duration=0.5) # убираем шум
            audio = sr.listen(source=mic, phrase_time_limit=5)
            query = sr.recognize_google(audio_data=audio, language='ru-RU').lower()

        return query
    except speech_recognition.UnknownValueError:
        return 'Не понял, что ты сказал'

def greeting():
    return 'Привет, вафля!'

def play_music():
    music_file = 'D:/virtuals_projects/voice/music/test.mp3'
    os.startfile(music_file)

    return f'Включил {music_file.split('/')[1]}'


def create_task():
    print('Что-то добавим в список')

    query = listen_command()

    with open('todo_list.txt', 'a', encoding='utf-8') as file:
        print(f'[+] {query}', file=file)

    return f'Задача {query} записана!'


def main():
    query = listen_command()

    for k, v in commands_dict['commands'].items():
        if query in v:
            print(globals()[k]())


if __name__ == '__main__':
    main()


