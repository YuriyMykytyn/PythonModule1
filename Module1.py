from googletrans import Translator, LANGUAGES
import os
import asyncio

translator = Translator()
filename = "MyData.txt"

async def TransLate(text: str, lang: str) -> str:
    try:
        lang_code = lang.lower()
        # Якщо користувач ввів не код, а назву мови (наприклад, 'french')
        if lang_code not in LANGUAGES:
            for code, name in LANGUAGES.items():
                if name.lower() == lang.lower():
                    lang_code = code
                    break
        translated = await translator.translate(text, dest=lang_code)
        return translated.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def save_data(a, b, c, lang):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"{lang}\n{a} {b} {c}")

def read_data():
    if not os.path.exists(filename):
        return None
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if len(lines) < 2:
                return None
            lang = lines[0].strip().lower()
            nums = list(map(float, lines[1].split()))
            return lang, nums
    except:
        return None

def process_numbers(nums):
    return [x**2 if x > 0 else x for x in nums]

def compare_mods(nums):
    abs_vals = [abs(x) for x in nums]
    equal = []
    for i in range(3):
        for j in range(i + 1, 3):
            if abs_vals[i] == abs_vals[j]:
                equal.append(f"|{nums[i]}| = |{nums[j]}|")
    if equal:
        order = sorted(range(3), key=lambda i: abs_vals[i])
        return f"|{nums[order[0]]}| = |{nums[order[1]]}| < |{nums[order[2]]}|"
    else:
        order = sorted(range(3), key=lambda i: abs_vals[i])
        return f"|{nums[order[0]]}| < |{nums[order[1]]}| < |{nums[order[2]]}|"

async def main():
    data = read_data()

    if not data:
        try:
            a, b, c = map(float, input("Введіть три числа a, b, c: ").split())
        except:
            print("Некоректне введення чисел.")
            return

        lang = input("Введіть код або назву мови (наприклад, uk, en, fr, de, spanish): ").strip().lower()
        save_data(a, b, c, lang)
        msg = f"Дані збережено в файл {filename}"
        translated_msg = await TransLate(msg, lang)
        print(translated_msg)
    else:
        lang, nums = data
        msg1 = f"Три числа a, b, c: {nums[0]} {nums[1]} {nums[2]}"
        msg2 = "Додатні возвести в квадрат, а від’ємні залишити без змін, порівняти модулі отриманих чисел."

        print(await TransLate(msg1, lang))
        print(await TransLate(msg2, lang))

        result = process_numbers(nums)
        print(*result)
        print(await TransLate(compare_mods(result), lang))

if __name__ == "__main__":
    asyncio.run(main())
