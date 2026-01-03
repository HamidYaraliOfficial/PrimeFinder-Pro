# PrimeFinder Pro

## English

### Overview
**PrimeFinder Pro** is a powerful and elegant desktop application built with Python and PyQt6, designed to check if a number is prime and find all prime numbers within a specified range. It features a modern, customizable interface with multiple themes, full multilingual support, history tracking, CSV export, and animated elements for an engaging user experience.

### Key Features
- **Prime Checking**: Quickly determine if a single number is prime using an optimized algorithm.
- **Range Search**: Find all prime numbers between a start and end value with progress feedback.
- **History Management**: Track all operations with timestamps, inputs, and results; export to CSV.
- **Multi-Language Support**: English, فارسی (Persian with RTL), 中文 (Chinese), Русский (Russian) – fully translated UI.
- **Theme Customization**: Windows 11, Light, Dark, Default, Red, and Blue themes with distinct color palettes.
- **Modern UI**: Styled buttons, rounded corners, professional fonts, and smooth layout.
- **Settings Dialog**: Change language and theme on-the-fly with instant application.
- **Extra Options Tab**: Placeholder for 50+ customizable options (future extensions).
- **Status Bar & Toolbars**: Clear feedback and quick access actions.
- **Cross-Platform**: Runs seamlessly on Windows, macOS, and Linux.

### Requirements
- Python 3.8+
- PyQt6

### Installation
1. Ensure Python is installed.
2. Install the required package:
   ```bash
   pip install PyQt6
   ```
3. Run the application:
   ```bash
   python PrimeFinderPro.py
   ```

### Usage
- **Check Prime Tab**: Enter a number and click "Check if Prime" to see the result.
- **Find Primes Tab**: Set start/end values and click "Find Primes in Range" to list all primes.
- **History Tab**: View past operations; clear or export to CSV.
- **Settings**: Access via menu to switch language or theme instantly.
- **Extras Tab**: Scrollable area with 50 placeholder options for future features.

### Screenshots
- Clean tabbed interface with input controls  
- Prime range results in readable text area  
- History table with sortable columns  
- Persian RTL layout with complete translation  
- Dark and Red/Blue custom themes  

### Technical Highlights
- **Optimized Prime Detection**: Efficient trial division up to √n with 6k±1 optimization.
- **SymPy-Ready Foundation**: Structured for easy extension to symbolic math.
- **Modular Design**: Separate managers for theme, language, and history.
- **Dynamic UI Updates**: Real-time retranslation and theming without restart.

### Contributing
Contributions are welcome! Add new algorithms, visualizations, or translations. Submit issues or pull requests.

### License
MIT License – Free to use, modify, and distribute.

---

## فارسی

### بررسی اجمالی
**PrimeFinder Pro** یک برنامه دسکتاپ قدرتمند و زیبا است که با پایتون و PyQt6 ساخته شده و برای بررسی اول بودن یک عدد و یافتن تمام اعداد اول در یک محدوده طراحی شده است. این برنامه دارای رابط کاربری مدرن و قابل‌تنظیم با تم‌های متعدد، پشتیبانی کامل چندزبانه، ردیابی تاریخچه، خروجی CSV و عناصر انیمیشنی برای تجربه کاربری جذاب است.

### ویژگی‌های کلیدی
- **بررسی اول بودن**: به‌سرعت تشخیص دهید که یک عدد اول است یا خیر با الگوریتم بهینه.
- **جستجو در محدوده**: یافتن تمام اعداد اول بین دو مقدار با بازخورد پیشرفت.
- **مدیریت تاریخچه**: ردیابی تمام عملیات با زمان، ورودی و نتایج؛ خروجی به CSV.
- **پشتیبانی چندزبانه**: انگلیسی، فارسی (با راست‌چین)، چینی، روسی – ترجمه کامل رابط کاربری.
- **تم‌های سفارشی**: ویندوز ۱۱، روشن، تاریک، پیش‌فرض، قرمز و آبی با پالت‌های رنگی متمایز.
- **رابط کاربری مدرن**: دکمه‌های استایل‌دار، گوشه‌های گرد، فونت‌های حرفه‌ای و چیدمان نرم.
- **دیالوگ تنظیمات**: تغییر زبان و تم به‌صورت لحظه‌ای از طریق منو.
- **تب گزینه‌های اضافی**: ناحیه اسکرول‌شونده با ۵۰ گزینه placeholder برای توسعه آینده.
- **نوار وضعیت و ابزار**: بازخورد شفاف و دسترسی سریع به عملیات.
- **چندپلتفرمی**: اجرا بدون مشکل روی ویندوز، مک‌اواس و لینوکس.

### پیش‌نیازها
- پایتون ۳.۸ یا بالاتر
- PyQt6

### نصب
۱. پایتون را نصب کنید.
۲. بسته موردنیاز را نصب کنید:
   ```bash
   pip install PyQt6
   ```
۳. برنامه را اجرا کنید:
   ```bash
   python PrimeFinderPro.py
   ```

### نحوه استفاده
- **تب بررسی اول بودن**: عدد را وارد کنید و روی "بررسی اول بودن" کلیک کنید.
- **تب یافتن اعداد اول**: مقادیر شروع/پایان را تنظیم کنید و روی "یافتن اعداد اول در محدوده" کلیک کنید.
- **تب تاریخچه**: عملیات گذشته را ببینید؛ پاک کنید یا به CSV خروجی بگیرید.
- **تنظیمات**: از منو دسترسی پیدا کنید تا زبان یا تم را فوراً تغییر دهید.
- **تب اضافی**: ناحیه اسکرول‌شونده با ۵۰ گزینه برای ویژگی‌های آینده.

### تصاویر
- رابط تب‌دار تمیز با کنترل‌های ورودی  
- نتایج محدوده اعداد اول در ناحیه متن قابل‌خواندن  
- جدول تاریخچه با ستون‌های قابل مرتب‌سازی  
- چیدمان فارسی راست‌چین با ترجمه کامل  
- تم‌های تاریک و قرمز/آبی سفارشی  

### نکات فنی
- **تشخیص اول بهینه**: تقسیم آزمایشی کارآمد تا √n با بهینه‌سازی ۶k±۱.
- **پایه آماده SymPy**: ساختار برای گسترش آسان به ریاضیات نمادین.
- **طراحی ماژولار**: مدیریت جداگانه تم، زبان و تاریخچه.
- **به‌روزرسانی پویای UI**: ترجمه و تم‌بندی لحظه‌ای بدون نیاز به ری‌استارت.

### مشارکت
از مشارکت استقبال می‌شود! الگوریتم‌های جدید، visualization یا ترجمه اضافه کنید. مسائل یا pull request ارسال کنید.

### مجوز
مجوز MIT – آزاد برای استفاده، تغییر و توزیع.

---

## 中文

### 概述
**PrimeFinder Pro** 是一款功能强大且优雅的桌面应用程序，使用 Python 和 PyQt6 构建，用于检查单个数字是否为素数以及在指定范围内查找所有素数。它拥有现代、可定制界面，支持多种主题、完整多语言、历史记录、CSV 导出和动画元素，提供引人入胜的用户体验。

### 主要功能
- **素数检查**：使用优化算法快速判断单个数字是否为素数。
- **范围搜索**：在起始和结束值之间查找所有素数，带进度反馈。
- **历史管理**：记录所有操作，包括时间戳、输入和结果；支持导出为 CSV。
- **多语言支持**：英语、波斯语（RTL）、中文、俄语 – 完全本地化的 UI。
- **主题自定义**：Windows 11、明亮、暗黑、默认、红色和蓝色主题，独特配色方案。
- **现代 UI**：样式按钮、圆角、专业字体和平滑布局。
- **设置对话框**：通过菜单即时更改语言或主题。
- **额外选项标签**：带 50+ 占位选项的可滚动区域（用于未来扩展）。
- **状态栏与工具栏**：清晰反馈和快速操作访问。
- **跨平台**：在 Windows、macOS 和 Linux 上无缝运行。

### 要求
- Python 3.8+
- PyQt6

### 安装
1. 确保已安装 Python。
2. 安装所需包：
   ```bash
   pip install PyQt6
   ```
3. 运行应用程序：
   ```bash
   python PrimeFinderPro.py
   ```

### 使用方法
- **检查素数标签**：输入数字，点击“检查是否为素数”查看结果。
- **查找素数标签**：设置起始/结束值，点击“在范围内查找素数”列出所有素数。
- **历史标签**：查看过去操作；清除或导出为 CSV。
- **设置**：通过菜单访问，立即切换语言或主题。
- **额外标签**：可滚动区域，含 50 个占位选项用于未来功能。

### 截图
- 干净的标签式界面，带输入控件  
- 素数范围结果在可读文本区域  
- 带可排序列的历史表格  
- 波斯语 RTL 界面，完整翻译  
- 暗黑和红色/蓝色自定义主题  

### 技术亮点
- **优化的素数检测**：高效试除法至 √n，带 6k±1 优化。
- **SymPy 就绪基础**：便于扩展至符号数学。
- **模块化设计**：主题、语言和历史独立管理。
- **动态 UI 更新**：无需重启的实时重翻译和主题切换。

### 贡献
欢迎贡献！添加新算法、可视化或翻译。提交问题或 Pull Request。

### 许可证
MIT 许可证 – 免费用于个人、教育和商业用途。