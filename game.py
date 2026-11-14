import random
import time

def print_pause(text, delay=1):
    """Выводит текст и делает небольшую паузу для эффекта чтения"""
    print(text)
    time.sleep(delay)

def main_game():
    player_hp = 100
    max_hp = 100
    player_attack = 15
    gold = 30  # стартовый капитал
    inventory = []
    
    # Новые переменные для арбалета
    crossbow_ammo = 0  # Количество стрел

    print("🏰 ДОБРО ПОЖАЛОВАТЬ В УЛУЧШЕННУЮ RPG-ИГРУ!\n")
    player_name = input("Введите имя вашего героя: ").strip() or "Рыцарь"
    print_pause(f"\nПриветствуем тебя, {player_name}! Твоё приключение начинается.")

    while player_hp > 0:
        print("\n" + "=" * 60)
        # Выводим инфо о герое, включая арбалет и стрелы, если они есть
        status_line = f"📊 {player_name} | HP: {player_hp}/{max_hp} | Атака: {player_attack} ⚔️ | Золото: {gold} 🪙"
        if "Арбалет" in inventory:
            status_line += f" | Стрелы: {crossbow_ammo} 🏹"
        print(status_line)
        print("=" * 60)
        
        print("Куда отправимся?")
        print("1. Пойти в тёмный лес 🌲 (поиск монстров и сокровищ)")
        print("2. Зайти в таверну 🍺 (лечение за 15 золотых)")
        print("3. Посетить лавку торговца 🛒 (купить оружие, стрелы или зелье)")
        print("4. Использовать зелье из инвентаря 🧪")
        print("5. Выйти из игры 🚪")

        choice = input("\nВыберите действие (1-5): ").strip()

        # --- ВАРИАНТ 1: ТЁМНЫЙ ЛЕС ---
        if choice == "1":
            event = random.choice(["monster", "chest", "monster", "potion"])

            if event == "monster":
                monster_hp = random.randint(35, 60)
                monster_attack = random.randint(10, 16)
                print_pause("\n⚔️ Из кустов выскочил свирепый Лесной Гоблин!")

                while monster_hp > 0 and player_hp > 0:
                    print(f"\n👹 Здоровье Гоблина: {monster_hp} HP | 🛡 Ваше здоровье: {player_hp} HP")
                    
                    # Динамическое меню боя в зависимости от наличия арбалета
                    if "Арбалет" in inventory:
                        print("1. Атаковать мечом 🗡️")
                        print(f"2. Стрелять из арбалета 🏹 (Стрел: {crossbow_ammo})")
                        print("3. Попытаться сбежать 🏃")
                        fight_choice = input("Ваш ход (1-3): ").strip()
                    else:
                        print("1. Атаковать мечом 🗡️")
                        print("2. Попытаться сбежать 🏃")
                        fight_choice = input("Ваш ход (1-2): ").strip()

                    # Логика удара мечом
                    if fight_choice == "1":
                        damage = random.randint(player_attack - 4, player_attack + 4)
                        monster_hp -= damage
                        print_pause(f"💥 Вы ударили мечом и нанесли Гоблину {damage} урона!")

                    # Логика стрельбы из арбалета (если он есть в инвентаре)
                    elif fight_choice == "2" and "Арбалет" in inventory:
                        if crossbow_ammo > 0:
                            crossbow_ammo -= 1
                            damage = random.randint(22, 32)  # Арбалет бьет больнее меча
                            monster_hp -= damage
                            print_pause(f"🎯 Вы выстрелили из арбалета! Мощный пронзительный удар нанёс {damage} урона! Осталось стрел: {crossbow_ammo}")
                        else:
                            print_pause("❌ У вас закончились стрелы! Вы зря потратили время, пытаясь выстрелить...")

                    # Логика побега (номер зависит от того, есть ли 3-й пункт меню)
                    elif (fight_choice == "3" and "Арбалет" in inventory) or (fight_choice == "2" and "Арбалет" not in inventory):
                        if random.random() < 0.5:
                            print_pause("🏃 Вы успешно сбежали с поля боя!")
                            break
                        else:
                            m_damage = random.randint(6, 12)
                            player_hp -= m_damage
                            print_pause(f"❌ Побег не удался! Гоблин ударил вас в спину на {m_damage} урона.")
                    else:
                        print("⚠️ Неверный выбор, вы замешкались в бою!")

                    # Ответный удар гоблина (если он еще жив)
                    if monster_hp > 0 and player_hp > 0:
                        m_damage = random.randint(monster_attack - 3, monster_attack + 3)
                        player_hp -= m_damage
                        print_pause(f"🩸 Гоблин огрызнулся и нанёс вам {m_damage} урона!")

                if monster_hp <= 0:
                    loot_gold = random.randint(20, 45)
                    gold += loot_gold
                    print_pause(f"\n🎉 Вы победили Гоблина и нашли {loot_gold} золотых монеток!")

            elif event == "chest":
                chest_gold = random.randint(30, 70)
                gold += chest_gold
                print_pause(f"\n📦 Вы нашли заброшенный сундук! Внутри оказалось {chest_gold} золотых.")

            elif event == "potion":
                inventory.append("Зелье")
                print_pause("\n🧪 В дупле старого дерева вы нашли лечебное Зелье!")

        # --- ВАРИАНТ 2: ТАВЕРНА ---
        elif choice == "2":
            if gold >= 15:
                gold -= 15
                player_hp = min(max_hp, player_hp + 40)
                print_pause(f"\n🍺 Вы отдохнули в таверне. Здоровье восстановлено до {player_hp} HP!")
            else:
                print_pause("\n❌ Недостаточно золота! Ночлег и ужин стоят 15 монет.")

        # --- ВАРИАНТ 3: МАГАЗИН ТОРГОВЦА ---
        elif choice == "3":
            print("\n🛒 Добро пожаловать в лавку торговца!")
            print("1. Улучшенный меч (+8 к атаке) — 50 золотых")
            print("2. Большое зелье лечения (+50 HP сразу) — 20 золотых")
            print("3. Боевой арбалет (мощное дальнобойное оружие) — 45 золотых")
            print("4. Пачка стрел (+5 штук) — 15 золотых")
            print("5. Назад в город")
            
            shop_choice = input("Выберите товар (1-5): ").strip()
            
            if shop_choice == "1":
                if gold >= 50:
                    gold -= 50
                    player_attack += 8
                    print_pause(f"\n✨ Вы купили острый меч! Ваша сила атаки теперь равна {player_attack}!")
                else:
                    print_pause("\n❌ У вас недостаточно золота для покупки меча.")
            elif shop_choice == "2":
                if gold >= 20:
                    gold -= 20
                    inventory.append("Зелье")
                    print_pause("\n🧪 Вы купили лечебное зелье и положили его в инвентарь.")
                else:
                    print_pause("\n❌ У вас недостаточно золота для покупки зелья.")
            elif shop_choice == "3":
                if "Арбалет" in inventory:
                    print_pause("\n⚠️ У вас уже есть арбалет!")
                elif gold >= 45:
                    gold -= 45
                    inventory.append("Арбалет")
                    crossbow_ammo += 3  # Даем 3 стрелы в подарок при покупке
                    print_pause("\n🏹 Вы приобрели арбалет! Торговец выдал вам стартовый набор из 3 стрел.")
                else:
                    print_pause("\n❌ Недостаточно золота для покупки арбалета (нужно 45).")
            elif shop_choice == "4":
                if "Арбалет" not in inventory:
                    print_pause("\n⚠️ Сначала купите арбалет, прежде чем покупать для него стрелы!")
                elif gold >= 15:
                    gold -= 15
                    crossbow_ammo += 5
                    print_pause(f"\n📦 Вы купили пачку стрел. Теперь у вас в запасе {crossbow_ammo} стрел!")
                else:
                    print_pause("\n❌ Недостаточно золота для покупки стрел (нужно 15).")
            elif shop_choice == "5":
                print("Выход из лавки...")
            else:
                print("⚠️ Неверный выбор.")

        # --- ВАРИАНТ 4: ИСПОЛЬЗОВАТЬ ЗЕЛЬЕ ---
        elif choice == "4":
            if "Зелье" in inventory:
                inventory.remove("Зелье")
                player_hp = min(max_hp, player_hp + 50)
                print_pause(f"\n🧪 Вы выпили зелье! Здоровье повышено до {player_hp} HP.")
            else:
                print_pause("\n❌ У вас нет зелий в инвентаре.")

        # --- ВАРИАНТ 5: ВЫХОД ---
        elif choice == "5":
            print_pause(f"\n👋 Спасибо за игру, {player_name}! Итоги приключения: золото — {gold}, атака — {player_attack}, стрел в запасе — {crossbow_ammo}")
            break
        else:
            print("⚠️ Введите число от 1 до 5.")

    if player_hp <= 0:
        print(f"\n💀 {player_name} пал в бою... Игра окончена.")

if __name__ == "__main__":
    main_game()