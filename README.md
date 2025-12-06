
#### Beginner explanation

- `README.md` is like a **front page + instructions** for your project.
- It’s written in Markdown (simple formatting language).
- It’s especially useful if future-you forgets how things work.

---

## 7. How it all works together in Codespaces

1. You push this repo to GitHub.
2. You create a Codespace from the repo.
3. GitHub:
   - sees `.devcontainer/devcontainer.json`,
   - starts a container using the Python image,
   - installs VS Code extensions,
   - runs `pip install -r requirements.txt`.
4. Inside the Codespace terminal, you run:

   ```bash
   python main.py
