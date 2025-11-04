import random

class Character:
    def __init__(self, name, hp, min_dmg, max_dmg):
        self._name = name
        self._hp = hp
        self._max_hp = hp
        self._min_dmg = min_dmg
        self._max_dmg = max_dmg

    @property
    def name(self):
        return self._name

    @property
    def hp(self):
        return self._hp

    def is_alive(self):
        return self._hp > 0

    def take_damage(self, damage):
        self._hp = max(0, self._hp - damage)

    def heal(self, amount):
        self._hp = min(self._max_hp, self._hp + amount)

    def attack(self):
        return random.randint(self._min_dmg, self._max_dmg)

    def special_ability(self):
        raise NotImplementedError("Этот метод должен быть реализован в подклассе.")

class Knight(Character):
    def __init__(self):
        super().__init__(name="Рыцарь", hp=100, min_dmg=10, max_dmg=20)
        self._potion = 0
        self._shield_cooldown = 0
        self._shield_active = False

    def add_potion(self):
        self._potion += 1

    def use_potion(self):
        if self._potion > 0:
            self.heal(30)
            self._potion -= 1
            print("🛡️ Рыцарь выпил зелье и восстановил 30 HP!")
            return True
        else:
            print("❌ У тебя нет зелий!")
            return False

    def try_block(self):
        if self._shield_cooldown == 0:
            self._shield_active = True
            self._shield_cooldown = 2
            print("🛡️ Рыцарь поднял щит! Следующая атака будет заблокирована.")
            return True
        else:
            print(f"❌ Щит недоступен. Осталось ходов: {self._shield_cooldown}")
            return False

    def reduce_cooldowns(self):
        if self._shield_cooldown > 0:
            self._shield_cooldown -= 1
        self._shield_active = False  # щит действует только 1 ход

    def take_damage(self, damage):
        if self._shield_active:
            print("🛡️ Щит полностью заблокировал атаку!")
            self._shield_active = False
        else:
            super().take_damage(damage)

    def level_up_hp(self):
        self._max_hp += 15
        self._hp = self._max_hp
        print("💖 Здоровье увеличено на 15!")

    def level_up_damage(self):
        self._min_dmg += 3
        self._max_dmg += 3
        print(f"⚔️ Урон увеличен! Теперь: {self._min_dmg}–{self._max_dmg}")

    def special_ability(self):
        return self.try_block()

class Enemy(Character):
    def __init__(self, name, hp, min_dmg, max_dmg, ability_cooldown=0):
        super().__init__(name, hp, min_dmg, max_dmg)
        self._ability_cooldown = ability_cooldown
        self._max_ability_cooldown = ability_cooldown

    def reduce_cooldowns(self):
        if self._ability_cooldown > 0:
            self._ability_cooldown -= 1

    def can_use_ability(self):
        return self._ability_cooldown == 0

    def reset_ability_cooldown(self):
        self._ability_cooldown = self._max_ability_cooldown


class Goblin(Enemy):
    def __init__(self):
        super().__init__("Гоблин", hp=30, min_dmg=5, max_dmg=10)

    def special_ability(self):
        return self.attack()


class Orc(Enemy):
    def __init__(self):
        super().__init__("Орк", hp=50, min_dmg=8, max_dmg=15)

    def special_ability(self):
        damage = random.randint(self._min_dmg, self._max_dmg) * 2
        print(f"👹 Орк в ярости! Наносит {damage} урона!")
        return damage


class Troll(Enemy):
    def __init__(self):
        super().__init__("Тролль", hp=70, min_dmg=10, max_dmg=18, ability_cooldown=3)

    def special_ability(self):
        if self.can_use_ability():
            self.reset_ability_cooldown()
            regen = 10
            self.heal(regen)
            print(f"🧌 Тролль восстановил {regen} HP!")
        return self.attack()


class Dragon(Enemy):
    def __init__(self):
        super().__init__("Дракон", hp=150, min_dmg=15, max_dmg=25, ability_cooldown=3)

    def special_ability(self):
        if self.can_use_ability():
            self.reset_ability_cooldown()
            damage = self._max_dmg * 2
            print(f"🔥 Дракон выдохнул огонь! Наносит {damage} урона!")
            return damage
        else:
            return self.attack()

def main():
    print("Добро пожаловать в игру «Рыцарь и Дракон»!\n")
    knight = Knight()
    enemies = [Goblin(), Orc(), Troll(), Dragon()]
    current_stage = 1

    for enemy in enemies:
        print(f"\n=== Этап {current_stage}: Бой с {enemy.name} ===")
        if not battle(knight, enemy):
            print("\n💀 Ты пал в бою...")
            print("Конец игры. Дракон уничтожил королевство.")
            return
        print(f"\n🎉 Ты победил {enemy.name}!")
        knight.add_potion()
        print("🎁 Ты получил зелье восстановления!")

        # прокачка
        if enemy.name != "Дракон":
            print("\nВыбери улучшение:")
            print("[1] +15 к максимальному здоровью")
            print("[2] +3 к минимальному и максимальному урону")
            while True:
                choice = input("Ваш выбор (1 или 2): ").strip()
                if choice == "1":
                    knight.level_up_hp()
                    break
                elif choice == "2":
                    knight.level_up_damage()
                    break
                else:
                    print("Неверный ввод. Введите 1 или 2.")
        current_stage += 1

    # фин концовка
    if knight.hp == knight._max_hp:
        print("\n✨ Ты победил Дракона, будто сам бог битв!")
        print("Люди провозгласили тебя Королём! Легендарная концовка!")
    else:
        print("\n🔥 Ты победил Дракона, но изранен и устал.")
        print("Королевство спасено, но тебе потребуется время на восстановление.")
    print("\nСпасибо за игру!")


def battle(knight, enemy):
    turn = 0
    while knight.is_alive() and enemy.is_alive():
        turn += 1
        print(f"\n--- Ход {turn} ---")
        print(f"❤️ {knight.name}: {knight.hp} HP")
        print(f"❤️ {enemy.name}: {enemy.hp} HP")
        print("\nЧто будешь делать?")
        print("[1] Атаковать")
        print("[2] Использовать зелье")
        print("[3] Использовать щит")
        if enemy.name == "Дракон":
            print("[4] Попытаться сбежать от Дракона!")
        print("(Введи 'godmode' в любой момент для активации чит-режима)")

        action = input("Ваш выбор: ").strip()
        print()

        # чит-код
        if action.lower() == "godmode":
            print("\n🦾 Активирован GOD MODE!")
            knight._hp = 999999
            knight._max_hp = 999999
            knight._min_dmg = 999999
            knight._max_dmg = 999999
        elif action == "1":
            dmg = knight.attack()
            enemy.take_damage(dmg)
            print(f"⚔️ Ты нанёс {dmg} урона!")
        elif action == "2":
            if not knight.use_potion():
                continue
        elif action == "3":
            knight.special_ability()
        elif action == "4" and enemy.name == "Дракон":
            print("\n💨 Ты разворачиваешься и убегаешь в последний момент...")
            print("Дракон смеётся, видя твой страх.")
            print("\n🏚️ Деревня осталась беззащитной. Огонь пожрал всё...")
            print("Ты выжил... но стал изгоем.")
            print("\nКонец игры: Беглец.")
            exit(0)
        else:
            print("Неверный ввод. Пропускаешь ход.")

        if not enemy.is_alive():
            break

        knight.reduce_cooldowns()
        enemy.reduce_cooldowns()

        # ход врага
        if isinstance(enemy, (Dragon, Troll)):
            if enemy.can_use_ability():
                dmg = enemy.special_ability()
                knight.take_damage(dmg)
            else:
                dmg = enemy.attack()
                knight.take_damage(dmg)
                print(f"👹 {enemy.name} атакует! Наносит {dmg} урона.")
        else:
            dmg = enemy.attack()
            knight.take_damage(dmg)
            print(f"👹 {enemy.name} атакует! Наносит {dmg} урона.")

        if not knight.is_alive():
            return False

    return knight.is_alive()

if __name__ == "__main__":
    main()