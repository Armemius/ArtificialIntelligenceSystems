from pyswip import Prolog

prolog = Prolog()
prolog.consult("../lab-1/warhammer.pl")


def get_user_interests():
    """Интерактивный выбор интересов пользователя"""
    print("\n" + "=" * 60)
    print("ЭКСПЕРТНАЯ СИСТЕМА ВЫБОРА ФРАКЦИИ WARHAMMER 40K")
    print("=" * 60)
    print("\nПривет! Эта система поможет тебе выбрать фракцию в Warhammer 40k")
    print("на основе твоих интересов и предпочтений.\n")

    available_interests = {
        "1": ("псионика", "psykers"),
        "2": ("инопланетяне", "aliens"),
        "3": ("технологии", "technology"),
        "4": ("человечество", "humans"),
        "5": ("хаос", "chaos"),
        "6": ("стратегия", "strategy"),
        "7": ("экшен", "action"),
    }

    print(
        "Выбери интересы, которые тебя привлекают (введи номера через запятую):"
    )
    for key, (rus, _) in available_interests.items():
        print(f"  {key}. {rus.capitalize()}")

    while True:
        user_choice = input("\nТвой выбор (например: 1,3,5): ").strip()
        choices = [c.strip() for c in user_choice.split(",")]

        if all(c in available_interests for c in choices):
            interests = [available_interests[c][1] for c in choices]
            interest_names = [available_interests[c][0] for c in choices]
            return interests, interest_names
        else:
            print("Ошибка! Введи корректные номера из списка.")


def get_recommendations(interests):
    """Получение рекомендаций на основе интересов"""
    mapping = {
        "psykers": "warp_related",
        "aliens": "xenos_threat",
        "technology": "strong_in_tech",
        "humans": "part_of_imperium",
        "chaos": "is_heretic",
        "strategy": "strong_in_tech",
        "action": "part_of_imperium",
    }

    recommendations = set()
    for interest in interests:
        if interest in mapping:
            predicate = mapping[interest]
            query = f"{predicate}(Faction)."
            for result in prolog.query(query):
                if "Faction" in result:
                    recommendations.add(result["Faction"])

    return recommendations


def show_faction_details(faction):
    """Показать детальную информацию о фракции"""
    print(f"\n{'='*60}")
    print(f"ИНФОРМАЦИЯ О ФРАКЦИИ: {faction.upper().replace('_', ' ')}")
    print(f"{'='*60}\n")

    # Лидер фракции
    leader_query = f"leader({faction}, Leader)."
    leaders = [res["Leader"] for res in prolog.query(leader_query)]
    if leaders:
        print(f"🎖️  Лидер: {', '.join(leaders)}")

    # Часть Империума?
    imperium_query = f"part_of_imperium({faction})."
    if list(prolog.query(imperium_query)):
        print("⚔️  Принадлежность: Часть Империума Человечества")
    else:
        print("⚔️  Принадлежность: Независимая фракция")

    # Враги фракции
    enemies_query = f"are_enemies({faction}, Enemy)."
    enemies = [res["Enemy"] for res in prolog.query(enemies_query)]
    if enemies:
        print(f"💀 Враги: {', '.join([e.replace('_', ' ') for e in enemies])}")

    # Связь с Варпом
    warp_query = f"warp_related({faction})."
    if list(prolog.query(warp_query)):
        print("🔮 Использует силы Варпа")

    # Технологичность
    tech_query = f"strong_in_tech({faction})."
    if list(prolog.query(tech_query)):
        print("🔧 Сильна в технологиях")


def interactive_menu(recommendations):
    """Интерактивное меню для изучения рекомендаций"""
    factions_list = list(recommendations)

    while True:
        print(f"\n{'='*60}")
        print("ЧТО ХОЧЕШЬ СДЕЛАТЬ ДАЛЬШЕ?")
        print(f"{'='*60}")
        print("\n1. Узнать подробности о рекомендованной фракции")
        print("2. Узнать о любой другой фракции")
        print("3. Начать заново")
        print("4. Выход")

        choice = input("\nТвой выбор (1-4): ").strip()

        if choice == "1":
            if not factions_list:
                print("\nНет рекомендованных фракций.")
                continue

            print("\nРекомендованные фракции:")
            for i, faction in enumerate(factions_list, 1):
                print(f"  {i}. {faction.replace('_', ' ').title()}")

            faction_choice = input(
                f"\nВыбери номер фракции (1-{len(factions_list)}): "
            ).strip()
            try:
                idx = int(faction_choice) - 1
                if 0 <= idx < len(factions_list):
                    show_faction_details(factions_list[idx])
                else:
                    print("Неверный номер!")
            except ValueError:
                print("Введи число!")

        elif choice == "2":
            faction_name = (
                input(
                    "\nВведи название фракции (на английском, например: orks): "
                )
                .strip()
                .lower()
                .replace(" ", "_")
            )
            show_faction_details(faction_name)

        elif choice == "3":
            return True  # Начать заново

        elif choice == "4":
            print("\n👋 До встречи в мрачной тьме далёкого будущего!")
            return False  # Выход

        else:
            print("Неверный выбор! Попробуй снова.")


def main():
    """Главная функция программы"""
    while True:
        interests, interest_names = get_user_interests()
        recommendations = get_recommendations(interests)

        # Вывод результатов
        print(f"\n{'='*60}")
        print("РЕКОМЕНДАЦИИ НА ОСНОВЕ ТВОИХ ИНТЕРЕСОВ")
        print(f"{'='*60}")
        print(f"\nТвои интересы: {', '.join(interest_names)}\n")

        if recommendations:
            print("🎯 Рекомендуемые фракции:")
            for i, rec in enumerate(recommendations, 1):
                print(f"  {i}. {rec.replace('_', ' ').title()}")
        else:
            print("⚠️  Нет точных совпадений.")
            print(
                "Рекомендуем начать с Imperium of Man - универсальная фракция."
            )
            recommendations = {"imperium_of_man"}

        if not interactive_menu(recommendations):
            break


# Запуск программы
if __name__ == "__main__":
    main()
