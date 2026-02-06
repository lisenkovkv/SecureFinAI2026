Question  
↓  
Query decomposition  
↓  
Targeted retrieval (structured + unstructured)  
↓  
Source validation  
↓  
Numeric / temporal validation  
↓  
Answer synthesis OR abstain  

---

Source validation (killer feature)

Минимум:

≥2 источника для числовых фактов

если цифры различаются → флаг conflict

---

Numeric & temporal guardrails

Обязательно:

парсить числа отдельно (regex / structured extraction)

проверять:

единицы измерения

проценты vs абсолюты

запрещать LLM придумывать числа

---

Abstention policy (секретное оружие)

Фраза:

“No reliable public data was found to answer this question.”

— лучше, чем уверенный бред.

Реализация:

confidence score < threshold

недостаточно источников

временная неоднозначность

---

Типичные ошибки участников

❌ “Latest data” без указания даты
❌ Смешение FY и calendar year
❌ Использование Yahoo Finance без проверки
❌ Ответ без источников
❌ “Approximately” вместо точного значения

---

Минимальный MVP (что делать первым)

Реализовать query decomposition

Гибридный retrieval

Запрет генерации чисел без источника

Abstain-policy

Логирование всех шагов

---

Формат результата поиска
[  
  {  
    "source": "Reuters",  
    "date": "2023-08-24",  
    "url": "...",  
    "text": "Nvidia reported revenue of $13.5B in Q2 2023..."  
  }  
]  

---

Минимальные правила

минимум 1 источник → можно ответить

цифры → лучше 2 источника

нет даты → источник слабый

---

Извлечение чисел (НЕ через LLM)

🔥 Очень важный момент

❌ Плохо:

“LLM, напиши revenue”

✅ Хорошо:

regex

таблицы

структурное извлечение

📤 Пример
{
  "value": 13.5,
  "unit": "USD billions",
  "period": "Q2 2023",
  "source": "Reuters"
}

❓ Как формируем ответ

Числа → из structured data

Текст → из LLM

Источники → явно

---

Пример ответа

`Nvidia’s` revenue `increased` from `$7.2B` in `Q2 2022` to `$13.5B` in `Q2 2023` following the `AI boom`.
Sources: `Reuters` (2022, 2023 earnings)