import subprocess
import xml.etree.ElementTree as ET

UI_FILE = "untitled copy.ui"          # Имя вашего исходного .ui файла
CLEAN_UI = "main_clean.ui"   # Временный файл без стилей
PY_FILE = "ui_main.py"       # Итоговый .py файл
QSS_FILE = "style.qss"       # Итоговый файл стилей

tree = ET.parse(UI_FILE)
root = tree.getroot()
qss_rules = []

# Проходим по всем виджетам в файле
for widget in root.findall(".//widget"):
    widget_class = widget.get("class")
    widget_name = widget.get("name")
    
    # Ищем свойство styleSheet именно у этого виджета (не у вложенных)
    style_prop = widget.find("./property[@name='styleSheet']")
    if style_prop is not None:
        string_tag = style_prop.find("string")
        if string_tag is not None and string_tag.text:
            raw_style = string_tag.text.strip()
            if raw_style:
                # Оборачиваем стиль в селектор Класс#ИмяВиджета
                formatted_rule = f"{widget_class}#{widget_name} {{\n{raw_style}\n}}"
                qss_rules.append(formatted_rule)
            
            # Удаляем свойство styleSheet из XML, чтобы оно не попало в .py
            widget.remove(style_prop)

# Записываем собранные стили в .qss
with open(QSS_FILE, "w", encoding="utf-8") as f:
    f.write("\n\n".join(qss_rules))

# Сохраняем очищенный .ui
tree.write(CLEAN_UI, encoding="utf-8", xml_declaration=True)

# Конвертируем очищенный .ui в .py 
# (Если используете PyQt6 или PyQt5, замените "pyside6-uic" на "pyuic6" или "pyuic5")
subprocess.run(["pyside6-uic", CLEAN_UI, "-o", PY_FILE], check=True)

print(f"Готово! Код в {PY_FILE}, стили в {QSS_FILE}")
