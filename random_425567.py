import random
import time
import sys

def display_victory_animation():
    """Анимация победы с звездами и числами 42, 55, 67"""
    
    victory_art = [
        "🎉" * 20,
        " " * 5 + "🌟" * 10,
        " " * 3 + "⭐" * 14,
        " " * 1 + "✨" * 18,
        "💫" * 20,
        " " * 2 + "🎊" * 16,
        " " * 4 + "🎖️" * 12,
        " " * 6 + "🏆" * 8,
    ]
    
    magic_numbers = [
        ("42️⃣ ", "Четыре-два","Братуха!!!"),
        ("55️⃣ ", "Пятьдесят-пять", "Слава боссу"),
        ("67️⃣ ", "Шестьдесят-семь", "сиксевен!")
    ]
    
    print("\n" + "=" * 60)
    
    # Анимация звезд
    for i in range(3):
        for line in victory_art:
            print(line)
            time.sleep(0.1)
    
    # Большая надпись ПОБЕДА
    print("\n" + " " * 15 + "🎮 ПОБЕДА! 🎮")
    print(" " * 10 + "✨" * 10 + "✨" * 10)
    
    # Отображение магических чисел
    print("\n" + "🌟" * 20)
    print(" МАГИЧЕСКИЕ ЧИСЛА ЭТОЙ ИГРЫ:".center(40))
    print("🌟" * 20 + "\n")
    
    for emoji, name, description in magic_numbers:
        print(f"  {emoji} {name}:")
        print(f"     📖 {description}")
        print(f"     {'⭐' * 5}\n")
        time.sleep(0.5)
    
    # Специальная звездная композиция
    print("\n" + " " * 10 + "ЗВЕЗДНАЯ КОМПОЗИЦИЯ:")
    
    # Создаем звездные паттерны для чисел
    star_patterns = {
        42: "⭐⭐⭐ ✨ ⭐⭐⭐ ✨ ⭐⭐⭐",
        55: "✨✨✨ ⭐ ✨✨✨ ⭐ ✨✨✨", 
        67: "⭐✨⭐ ✨ ⭐✨⭐ ✨ ⭐✨⭐"
    }
    
    for num, pattern in star_patterns.items():
        print(f"\n  Число {num}:")
        print(f"  {pattern}")
        print(f"  {'🔢' * 5} {'⭐' * 5}")
    
    # Финальный взрыв звезд
    print("\n" + " " * 5 + "ФИНАЛЬНЫЙ САЛЮТ ЗВЕЗД!")
    for _ in range(5):
        stars = ["⭐", "🌟", "✨", "💫", "☄️"]
        random.shuffle(stars)
        print(" " * 10 + " ".join(stars[:10]))
        time.sleep(0.2)
    
    print("\n" + "=" * 60)

def display_star_rating(attempts_used, total_attempts=42):
    """Показывает рейтинг в звездах"""
    
    # Вычисляем рейтинг (чем меньше попыток, тем больше звезд)
    percentage = ((total_attempts - attempts_used) / total_attempts) * 100
    
    if percentage >= 90:
        stars = 5
        rating = "⭐⭐⭐⭐⭐ ГЕНИАЛЬНО!"
    elif percentage >= 70:
        stars = 4
        rating = "⭐⭐⭐⭐ ОТЛИЧНО!"
    elif percentage >= 50:
        stars = 3
        rating = "⭐⭐⭐ ХОРОШО!"
    elif percentage >= 30:
        stars = 2
        rating = "⭐⭐ НЕПЛОХО!"
    else:
        stars = 1
        rating = "⭐ МОЖНО ЛУЧШЕ!"
    
    print("\n" + "🌟" * 25)
    print(" ТВОЙ ЗВЕЗДНЫЙ РЕЙТИНГ: ".center(40))
    print("🌟" * 25 + "\n")
    
    # Отображение звезд прогресс-баром
    filled_stars = "⭐" * stars
    empty_stars = "☆" * (5 - stars)
    print(f"  Рейтинг: {filled_stars}{empty_stars}")
    print(f"  {rating}")
    print(f"  Использовано попыток: {attempts_used}/{total_attempts}")
    print(f"  Эффективность: {percentage:.1f}%")
    
    # Специальные достижения
    print("\n  🏆 ДОСТИЖЕНИЯ:")
    
    achievements = []
    if attempts_used <= 10:
        achievements.append("🔮 легенда фуги (≤10 попыток)")
    if attempts_used == total_attempts:
        achievements.append("🎯 6055! (все попытки использованы)")
    if attempts_used <= total_attempts // 2:
        achievements.append("🚀 67!менее чем за половину попыток! (≤21 попытки)")
    
    if achievements:
        for achievement in achievements:
            print(f"    ✨ {achievement}")
    else:
        print("    📈 надо тренироваться бро!")
    
    print("\n" + "🌟" * 25)

def number_guessing_game():
    """Игра 'Угадай число' от 0 до 1000 с 42 попытками"""
    
    # Генерация случайного числа
    secret_number = random.randint(0, 1000)
    total_attempts = 42
    attempts_used = 0
    guessed = False
    
    print("🎮" * 20)
    print("🌟 ЗВЕЗДНАЯ ИГРА 'УГАДАЙ ЧИСЛО' 🌟")
    print("🎮" * 20 + "\n")
    
    print("✨" * 50)
    print("   У тебя есть 42 попытки, чтобы угадать число от 0 до 1000!")
    print("   За победу получишь звездный рейтинг и магические числа!")
    print("✨" * 50 + "\n")
    
    # Показываем магические числа в начале
    print("   МАГИЧЕСКИЕ ЧИСЛА ЭТОЙ ИГРЫ:")
    print("   🔢 42 - Количество попыток")
    print("   🔢 55 - Звезд в анимации")
    print("   🔢 67 - Год первого полета в космос")
    print("\n" + "🚀" * 25)
    
    # Основной игровой цикл
    for current_attempt in range(1, total_attempts + 1):
        attempts_used = current_attempt
        
        print(f"\n📊 ПОПЫТКА №{current_attempt} из {total_attempts}")
        print(f"   {'⭐' * (current_attempt % 10 or 1)}")
        
        # Получение ввода от пользователя
        while True:
            try:
                guess = int(input("   Введи число (0-1000): "))
                if 0 <= guess <= 1000:
                    break
                else:
                    print("   ⚠️  Число должно быть от 0 до 1000!")
            except ValueError:
                print("   ⚠️  Введи целое число!")
        
        # Проверка догадки
        if guess == secret_number:
            guessed = True
            
            # Звездная анимация победы
            print("\n" + "💥" * 30)
            print("   🎯 ТЫ ПОПАЛ В ЦЕЛЬ! 🎯")
            print("💥" * 30)
            
            time.sleep(1)
            
            # Показываем анимацию победы
            display_victory_animation()
            
            # Показываем звездный рейтинг
            display_star_rating(attempts_used, total_attempts)
            
            # Специальное сообщение с магическими числами
            print("\n" + "🔮" * 25)
            print("   ЗАПОМНИ МАГИЧЕСКИЕ ЧИСЛА:")
            print(f"   🎲 42 - твои попытки")
            print(f"   🌟 55 - звезд в анимации")
            print(f"   🚀 67 - год космической эры")
            print("🔮" * 25)
            
            break
            
        elif guess < secret_number:
            # Создаем визуальную подсказку
            distance = secret_number - guess
            if distance > 200:
                arrow = "⬆️⬆️⬆️"
                hint = "НАМНОГО БОЛЬШЕ"
            elif distance > 100:
                arrow = "⬆️⬆️"
                hint = "ЗНАЧИТЕЛЬНО БОЛЬШЕ"
            else:
                arrow = "⬆️"
                hint = "БОЛЬШЕ"
                
            print(f"   {arrow} {hint} чем {guess}")
            
        else:
            # Создаем визуальную подсказку
            distance = guess - secret_number
            if distance > 200:
                arrow = "⬇️⬇️⬇️"
                hint = "НАМНОГО МЕНЬШЕ"
            elif distance > 100:
                arrow = "⬇️⬇️"
                hint = "ЗНАЧИТЕЛЬНО МЕНЬШЕ"
            else:
                arrow = "⬇️"
                hint = "МЕНЬШЕ"
                
            print(f"   {arrow} {hint} чем {guess}")
        
        # Показываем прогресс
        remaining = total_attempts - current_attempt
        
        if remaining == 20:
            print("   💡 Подсказка: осталось 20 попыток!")
            print("   🌟 Попробуй стратегию деления пополам!")
        elif remaining == 10:
            range_hint = f"Число между {max(0, secret_number-100)} и {min(1000, secret_number+100)}"
            print(f"   🔍 {range_hint}")
        elif remaining == 5:
            print("   ⚡ Осталось 5 попыток! Будь точнее!")
        elif remaining == 2:
            print("   🚨 ПОСЛЕДНИЕ ПОПЫТКИ! ВНИМАТЕЛЬНО!")
    
    # Если игрок не угадал
    if not guessed:
        print("\n" + "💔" * 25)
        print("   ПОПЫТКИ ЗАКОНЧИЛИСЬ!")
        print(f"   Загаданное число было: {secret_number}")
        print("💔" * 25)
        
        # Все равно показываем звездную анимацию (утешительную)
        print("\n" + "✨" * 25)
        print("   НО ТЫ ВСЕ РАВНО МОЛОДЕЦ!")
        print("   Вот твои магические числа:")
        print(f"   🎲 42 - количество попыток")
        print(f"   🌟 55 - босс")
        print(f"   🚀 67 - сиксевен!")
        print("✨" * 25)
        
        # Минимальный звездный рейтинг
        display_star_rating(total_attempts, total_attempts)
    
    # Предложение сыграть еще раз
    print("\n" + "🔄" * 25)
    play_again = input("   Сыграем еще раз? (да/нет): ").lower()
    
    if play_again in ['да', 'д', 'yes', 'y', 'lf', 'l']:
        print("\n" + "🔄 ЗАПУСК НОВОЙ ИГРЫ...")
        time.sleep(1)
        number_guessing_game()
    else:
        print("\n" + "🎓" * 25)
        print("   Спасибо за игру! Удачи!")
        print("   Не забудь добавить этот проект на GitHub!")
        print("   🚀 Пусть твои звезды сияют ярко! ✨")
        print("🎓" * 25)

# Запуск игры
if __name__ == "__main__":
    try:
        number_guessing_game()
    except KeyboardInterrupt:
        print("\n\n✨ Игра прервана. Возвращайся еще!")
    except Exception as e:
        print(f"\n⚠️  Произошла ошибка: {e}")
        print("🔄 Попробуй запустить игру снова!")