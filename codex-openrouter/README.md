# Codex через OpenRouter

1. Добавьте секцию `[model_providers.openrouter]` из местного
   `config.toml` в `~/.codex/config.toml`. Если секция уже есть,
   обновите её поля. При заданном `CODEX_HOME` используйте этот каталог
   вместо `~/.codex`.
2. Скопируйте `openrouter-deepseek.config.toml` в тот же каталог.
   Этот файл задаёт модель DeepSeek, провайдер OpenRouter и уровень
   рассуждения `medium` для профиля.
3. В Bash из корня проекта загрузите токен и запустите Codex.

   ```bash
   source ./codex-openrouter/openrouter-key.sh
   codex --profile openrouter-deepseek
   ```

`openrouter-key.sh` содержит экспорт `OPENROUTER_API_KEY` из исходного
`~/.bashrc`. Файл имеет права `0600` и исключён из Git. В другом клоне
создайте этот файл локально со своим ключом или добавьте строку
`export OPENROUTER_API_KEY='ваш-ключ'` в `~/.bashrc` и откройте новый Bash.
