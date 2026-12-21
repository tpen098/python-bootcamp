from abc import ABC, abstractmethod

from guizero import App, Box, Combo, ListBox, PushButton, Text, TextBox


class InsufficientEnergyError(ValueError):
    pass


class Character(ABC):
    def __init__(self, character_id, name, health=100, energy=50):
        if not character_id.isalnum():
            raise ValueError("Character ID must use only letters and digits")
        if health <= 0 or energy < 0:
            raise ValueError("Health must be positive and energy cannot be negative")

        self.character_id = character_id
        self.name = ""
        self.rename(name)
        self.max_health = health
        self.max_energy = energy
        self._health = health
        self._energy = energy

    @property
    def health(self):
        return self._health

    @property
    def energy(self):
        return self._energy

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def heal(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = min(self._health + amount, self.max_health)

    def take_damage(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = max(self._health - amount, 0)

    def rest(self):
        self._energy = self.max_energy

    def spend_energy(self, cost):
        if cost > self._energy:
            raise InsufficientEnergyError(f"Needs {cost} energy but has {self._energy}")

        self._energy -= cost

    @abstractmethod
    def use_skill(self, target):
        pass

    def __str__(self):
        return f"{self.character_id} {self.name} ({self._health} HP)"


class Knight(Character):
    def use_skill(self, target):
        self.spend_energy(20)
        target.take_damage(25)
        return f"{self.name} uses Power Strike on {target.name} for 25 damage"


class Mage(Character):
    def __init__(self, character_id, name, health=70, energy=80):
        super().__init__(character_id, name, health, energy)

    def use_skill(self, target):
        self.spend_energy(35)
        target.take_damage(40)
        return f"{self.name} casts Fireball on {target.name} for 40 damage"


class Party:
    def __init__(self):
        self.items = []

    def add(self, character):
        if self.find(character.character_id) is not None:
            raise ValueError("Character already exists")

        self.items.append(character)

    def find(self, character_id):
        for character in self.items:
            if character.character_id == character_id:
                return character

        return None

    def remove(self, character_id):
        character = self.find(character_id)

        if character is None:
            raise ValueError("Character not found")

        self.items.remove(character)


def create_sample_party():
    party = Party()
    party.add(Knight("C001", "Aria"))
    party.add(Mage("C002", "Bram"))
    party.add(Knight("C003", "Cora", health=120, energy=10))
    return party


def read_amount(text):
    if not text.strip().isdecimal():
        raise ValueError("Amount must be a whole number")

    return int(text)


def action_button(master, text, command, grid, color="#2563eb"):
    button = PushButton(master, text=text, command=command, grid=grid, width=9)
    button.bg = color
    button.text_color = "white"
    return button


class GameApp:
    def __init__(self, party):
        self.party = party

        self.app = App(title="Character Manager", width=680, height=380, bg="#f8fafc")
        Text(
            self.app, text="Character Manager", size=18, bold=True,
            color="white", bg="#4c1d95", width="fill", height=2,
        )
        Box(self.app, width="fill", height=12)

        body = Box(self.app, layout="grid")
        self.character_list = ListBox(
            body, items=[], command=self.show_selected,
            width=220, height=240, grid=[0, 0],
        )
        self.character_list.bg = "white"

        details = Box(body, grid=[1, 0], align="top")
        self.details_text = Text(details, text="Select a character", size=13)
        Box(details, width="fill", height=8)

        form = Box(details, layout="grid")
        Text(form, text="Amount", grid=[0, 0])
        self.amount_box = TextBox(form, width=10, grid=[1, 0])
        action_button(form, "Heal", self.heal, [2, 0])
        action_button(form, "Damage", self.damage, [3, 0])

        Text(form, text="Target", grid=[0, 1])
        self.target_combo = Combo(form, options=[], grid=[1, 1])
        action_button(form, "Use skill", self.use_skill, [2, 1])
        action_button(form, "Rest", self.rest, [3, 1])

        Text(form, text="New name", grid=[0, 2])
        self.name_box = TextBox(form, width=10, grid=[1, 2])
        action_button(form, "Rename", self.rename, [2, 2])
        action_button(form, "Remove", self.remove, [3, 2], color="#dc2626")

        self.refresh()

    def selected_character(self):
        if self.character_list.value is None:
            return None

        character_id = self.character_list.value.split()[0]
        return self.party.find(character_id)

    def show_selected(self):
        character = self.selected_character()

        if character is None:
            self.details_text.value = "Select a character"
            return

        self.details_text.value = (
            f"{character.name} the {type(character).__name__}\n"
            f"ID: {character.character_id}\n"
            f"Health: {character.health} / {character.max_health}\n"
            f"Energy: {character.energy} / {character.max_energy}"
        )

    def refresh(self):
        selected = self.character_list.value
        self.character_list.clear()
        selected_target = self.target_combo.value
        self.target_combo.clear()

        for character in self.party.items:
            self.character_list.append(str(character))
            self.target_combo.append(character.character_id)
            if selected and selected.split()[0] == character.character_id:
                self.character_list.value = str(character)

        if self.party.find(selected_target) is not None:
            self.target_combo.value = selected_target

        self.show_selected()

    def heal(self):
        character = self.selected_character()

        if character is None:
            self.app.warn("Heal", "Select a character first")
            return

        try:
            amount = read_amount(self.amount_box.value)
            character.heal(amount)
        except ValueError as error:
            self.app.error("Heal failed", str(error))

        self.refresh()

    def damage(self):
        character = self.selected_character()

        if character is None:
            self.app.warn("Damage", "Select a character first")
            return

        try:
            amount = read_amount(self.amount_box.value)
            character.take_damage(amount)
        except ValueError as error:
            self.app.error("Damage failed", str(error))

        self.refresh()

    def use_skill(self):
        character = self.selected_character()
        target = self.party.find(self.target_combo.value)

        if character is None or target is None:
            self.app.warn("Use skill", "Select a character and a target first")
            return

        if target is character:
            self.app.warn("Use skill", "Choose a different character as the target")
            return

        try:
            message = character.use_skill(target)
            self.app.info("Skill used", message)
        except ValueError as error:
            self.app.error("Skill failed", str(error))

        self.refresh()

    def rest(self):
        character = self.selected_character()

        if character is None:
            self.app.warn("Rest", "Select a character first")
            return

        character.rest()
        self.refresh()

    def rename(self):
        character = self.selected_character()

        if character is None:
            self.app.warn("Rename", "Select a character first")
            return

        try:
            character.rename(self.name_box.value)
        except ValueError as error:
            self.app.error("Rename failed", str(error))

        self.refresh()

    def remove(self):
        character = self.selected_character()

        if character is None:
            self.app.warn("Remove", "Select a character first")
            return

        try:
            self.party.remove(character.character_id)
        except ValueError as error:
            self.app.error("Remove failed", str(error))

        self.refresh()

    def run(self):
        self.app.display()


def main():
    application = GameApp(create_sample_party())
    application.run()


if __name__ == "__main__":
    main()
