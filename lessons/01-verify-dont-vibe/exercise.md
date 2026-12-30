# Exercise 01: Set up

1. Clone the repository and run the practice project's tests:

   ```bash
   git clone https://github.com/thejesh23/copilot-for-engineers
   ```

   ```bash
   cd copilot-for-engineers
   ```

   ```bash
   uv run pytest -q practice
   ```

   You should see `42 passed`.

2. List the labs:

   ```bash
   uv run tools/lab.py status
   ```

3. Install Copilot CLI with one of these three (npm works everywhere, the
   second is for Windows, the third for macOS and Linux), start it, and sign in with
   `/login`:

   ```bash
   npm install -g @github/copilot
   ```

   ```bash
   winget install GitHub.Copilot
   ```

   ```bash
   brew install --cask copilot-cli
   ```

   ```bash
   copilot
   ```

4. Ask it one question about the practice project, from inside
   `practice/waybill`:

   ```text
   What does this project do? Two sentences.
   ```

5. Type `/usage`. It shows what the session cost in AI credits. Copilot Free
   has a monthly allowance; the labs are small, and you will see how small.

**In VS Code instead:** open the folder `practice/waybill`, open the Chat
view, choose **Agent**, and ask the same question.

**If something does not work,** see [TROUBLESHOOTING.md](../../TROUBLESHOOTING.md).
