## 🤝 Contributing Guidelines
We welcome contributions! To keep our codebase clean and maintain a smooth workflow, please strictly follow these step-by-step contribution guidelines.

---

### Issue & Branch Creation
1. **Find or Create an Issue:** All work must be linked to an issue. If no issue exists, create one describing the bug or feature.
2. **Assign Labels & Project:** Ensure the issue has appropriate **Labels** (e.g., `bug`, `feature`, `documentation`) and is added to the repository **GitHub Project**.
3. **Branch from `develop`:** Create a new branch directly from the `develop` branch using the issue number and a descriptive name:
```bash
   git checkout develop
   git pull origin develop
   git checkout -b <issue-number>-<short-description>
   # Example: git checkout -b 42-add-feature-engineering
```