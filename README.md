# Django Blog — 個人部落格網站

使用 **Python Django** 開發的個人部落格網站，提供文章列表、文章詳細內容、Markdown 文章渲染及後台文章管理功能。

本專案使用 Django 建立網站架構，搭配 Bootstrap 進行響應式介面設計，並透過 Markdown 與 HTML Sanitization 提供文章格式化及基本安全防護。

## 專案展示

- 首頁：顯示最新發布的文章列表。
- 文章詳細頁：呈現完整文章內容。
- Django Admin：管理文章資料。
- Markdown：支援標題、粗體、清單、程式碼區塊等格式。

## 使用技術

| 技術 | 用途 |
|---|---|
| Python | 主要開發語言 |
| Django 5.2.19 | 後端 Web Framework |
| SQLite | 資料庫 |
| HTML5 | 網頁結構 |
| CSS3 | 網頁樣式 |
| JavaScript | 前端互動 |
| Bootstrap 5.3.8 | 響應式介面設計 |
| Markdown 3.11.2 | 文章格式轉換 |
| nh3 0.3.7 | HTML 清理與安全過濾 |

## 專案功能

### 1. 文章列表

- 顯示所有文章。
- 依照發布時間排序，最新文章優先顯示。
- 顯示文章標題、發布日期及內容摘要。
- 提供閱讀全文連結。
- 當沒有文章時顯示空狀態提示。

### 2. 文章詳細頁

- 透過文章 Slug 取得指定文章。
- 使用 Django `get_object_or_404()` 處理不存在的文章。
- 支援 Markdown 格式渲染。
- 提供返回首頁的導覽連結。

### 3. 後台文章管理

使用 Django Admin 管理文章資料，包含：

- 新增、修改及刪除文章。
- 文章標題與內容搜尋。
- 依照發布日期篩選。
- 透過文章標題預先產生 Slug。

### 4. Markdown 與安全性

使用 Markdown 將文章內容轉換成 HTML，支援：

- 標題與段落
- 粗體與斜體
- 有序及無序清單
- 引用區塊
- 程式碼區塊
- 表格與連結

另外使用 `nh3` 清理轉換後的 HTML，限制允許的 HTML 標籤、屬性及 URL Scheme，以降低 XSS（跨站腳本攻擊）風險。

## 專案結構

```text
mblog/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── db.sqlite3
│
├── mblog/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── mysite/
    ├── migrations/
    ├── static/
    │   └── mysite/
    │       └── css/
    │           └── style.css
    │
    ├── templates/
    │   └── mysite/
    │       ├── base.html
    │       ├── index.html
    │       └── post.html
    │
    ├── templatetags/
    │   └── markdown_extras.py
    │
    ├── admin.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## 安裝與執行

### 1. Clone 專案

```bash
git clone https://github.com/lulumin3327/DjangoProjects.git
cd DjangoProjects
```

如果 Repository 中的專案位於 `mblog` 子資料夾，請先進入該資料夾：

```bash
cd mblog
```

### 2. 建立虛擬環境

```bash
python -m venv .venv
```

啟動虛擬環境：

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
source .venv/bin/activate
```

### 3. 安裝套件

```bash
pip install -r requirements.txt
```

### 4. 執行資料庫遷移

```bash
python manage.py migrate
```

### 5. 建立管理員帳號（如需要）

```bash
python manage.py createsuperuser
```

### 6. 啟動開發伺服器

```bash
python manage.py runserver
```

開啟瀏覽器：

- 首頁：http://127.0.0.1:8000/
- 後台管理：http://127.0.0.1:8000/admin/

## 執行測試

使用 Django Test Framework 執行測試：

```bash
python manage.py test mysite
```

目前包含 7 項測試，涵蓋：

1. 首頁 HTTP 200 回應。
2. 首頁無文章時的空狀態。
3. 文章詳細頁正常顯示。
4. 不存在的文章回傳 HTTP 404。
5. Slug 唯一性驗證。
6. Markdown 格式渲染。
7. Markdown XSS 安全性測試。

目前測試結果：**7 tests passed**。

## 開發環境

- Python：3.13 / 3.14
- Django：5.2.19
- Database：SQLite
- Frontend Framework：Bootstrap 5.3.8

## 專案說明

本專案為 Django 網站實作課程作業，主要練習 Django 專案架構、資料模型、URL 路由、View、Template、Admin 後台管理、靜態檔案管理、Markdown 渲染及自動化測試。

---

**Author:** Lulumin  
**Repository:** https://github.com/lulumin3327/DjangoProjects