# Создай AGENTS.md и опиши данные

[Оглавление](../index.html) · [HTML](index.html) · [JSONL](conversation.jsonl)

## 2026-12-10 · 18:00:46 UTC

### Пользователь

Это проект про исследование РНК-связывающего белка PUM2. Данные лежат в табличке. Мы будем проводить exploratory data analysis и хотим получить мотив (или более точно модель энергии связывания белка с РНК). 
1) Создай AGENTS.md, описывающий проект и реализующий best practices
2) Сделай описание того, что находится в таблице. Перекодируй её в удобный для себя вид.

<details><summary>Ход работы</summary><p>Сначала осмотрю репозиторий и найду таблицу с данными.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;pwd &amp;&amp; rg --files -g &#x27;&quot;&#x27;&quot;&#x27;!*.ipynb_checkpoints*&#x27;&quot;&#x27;&quot;&#x27; | head -200&#x27;</pre><pre>/workspaces/codespaces-jupyter
requirements.txt
README.md
LICENSE
data/1-s2.0-S1097276519302825-mmc4.xlsx
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;ls -la &amp;&amp; git log --oneline -10 2&gt;/dev/null&#x27;</pre><pre>total 40
drwxrwxrwx+ 9 codespace nogroup   4096 Dec 10 18:00 .
drwxr-xrwx+ 4 codespace nogroup   4096 Dec 10 07:08 ..
dr-xr-xr-x  2 codespace codespace   40 Dec 10 18:00 .agents
dr-xr-xr-x  2 codespace codespace   40 Dec 10 18:00 .aws
dr-xr-xr-x  2 codespace codespace   40 Dec 10 18:00 .codex
drwxrwxrwx+ 2 codespace nogroup   4096 Dec 10 07:08 .devcontainer
drwxrwxrwx+ 8 codespace nogroup   4096 Dec 10 17:39 .git
-rw-rw-rw-  1 codespace nogroup     59 Dec 10 07:00 .gitignore
-rw-rw-rw-  1 codespace nogroup   1063 Dec 10 07:00 LICENSE
-rw-rw-rw-  1 codespace nogroup    706 Dec 10 07:00 README.md
drwxrwxrwx+ 2 codespace nogroup   4096 Dec 10 17:54 data
drwxrwxrwx+ 2 codespace nogroup   4096 Dec 10 17:55 notebooks
-rw-rw-rw-  1 codespace nogroup    164 Dec 10 07:00 requirements.txt
029143c Initial commit
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;cat README.md requirements.txt .gitignore; echo &quot;---NOTEBOOKS---&quot;; ls -la notebooks data&#x27;</pre><pre># GitHub Codespaces ♥️ Jupyter Notebooks

Welcome to your shiny new codespace! We&#x27;ve got everything fired up and running for you to explore Python and Jupyter notebooks.

You&#x27;ve got a blank canvas to work on from a git perspective as well. There&#x27;s a single initial commit with what you&#x27;re seeing right now - where you go from here is up to you!

Everything you do here is contained within this one codespace. There is no repository on GitHub yet. If and when you’re ready you can click &quot;Publish Branch&quot; and we’ll create your repository and push up your project. If you were just exploring then and have no further need for this code then you can simply delete your codespace and it&#x27;s gone forever.
ipywidgets==8.1.8
matplotlib==3.8.4
pandas==2.2.2
torch==2.13.0
torchvision==0.28.0
tqdm==4.66.4
pillow&gt;=12.1.1
fonttools&gt;=4.60.0
filelock&gt;=3.20.3
Pygments==2.20.0
notebooks/data
notebooks/cifar_net.pth
.ipynb_checkpoints/
---NOTEBOOKS---
data:
total 1396
drwxrwxrwx+ 2 codespace nogroup      4096 Dec 10 17:54 .
drwxrwxrwx+ 9 codespace nogroup      4096 Dec 10 18:00 ..
-rw-rw-rw-  1 codespace codespace 1418327 Dec 10 17:54 1-s2.0-S1097276519302825-mmc4.xlsx

notebooks:
total 8
drwxrwxrwx+ 2 codespace nogroup 4096 Dec 10 17:55 .
drwxrwxrwx+ 9 codespace nogroup 4096 Dec 10 18:00 ..
</pre></details>

<details><summary>Команда и вывод · код выхода 1</summary><pre>/bin/bash -c &#x27;python -c &quot;import pandas as pd; xl=pd.ExcelFile(&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;); print(xl.sheet_names)&quot;&#x27;</pre><pre>Traceback (most recent call last):
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/compat/_optional.py&quot;, line 135, in import_optional_dependency
    module = importlib.import_module(name)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/importlib/__init__.py&quot;, line 90, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1387, in _gcd_import
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1360, in _find_and_load
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1324, in _find_and_load_unlocked
ModuleNotFoundError: No module named &#x27;openpyxl&#x27;

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File &quot;&lt;string&gt;&quot;, line 1, in &lt;module&gt;
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/io/excel/_base.py&quot;, line 1567, in __init__
    self._reader = self._engines[engine](
                   ^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/io/excel/_openpyxl.py&quot;, line 552, in __init__
    import_optional_dependency(&quot;openpyxl&quot;)
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/compat/_optional.py&quot;, line 138, in import_optional_dependency
    raise ImportError(msg)
ImportError: Missing optional dependency &#x27;openpyxl&#x27;.  Use pip or conda to install openpyxl.
</pre></details>

<details><summary>Ход работы</summary><p>Таблица — это <code>.xlsx</code> (похоже, supplementary из Molecular Cell). Нужен <code>openpyxl</code>, установлю.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;pip install openpyxl 2&gt;&amp;1 | tail -5&#x27;</pre><pre>WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by &#x27;NewConnectionError(&#x27;&lt;pip._vendor.urllib3.connection.HTTPSConnection object at 0x7e728cc91d00&gt;: Failed to establish a new connection: [Errno -2] Name or service not known&#x27;)&#x27;: /simple/openpyxl/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by &#x27;NewConnectionError(&#x27;&lt;pip._vendor.urllib3.connection.HTTPSConnection object at 0x7e728cc92240&gt;: Failed to establish a new connection: [Errno -2] Name or service not known&#x27;)&#x27;: /simple/openpyxl/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by &#x27;NewConnectionError(&#x27;&lt;pip._vendor.urllib3.connection.HTTPSConnection object at 0x7e728cc922a0&gt;: Failed to establish a new connection: [Errno -2] Name or service not known&#x27;)&#x27;: /simple/openpyxl/
ERROR: Could not find a version that satisfies the requirement openpyxl (from versions: none)
ERROR: No matching distribution found for openpyxl
</pre></details>

<details><summary>Ход работы</summary><p>Установка упёрлась в сетевой sandbox — запрошу доступ вне sandbox.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;pip install openpyxl&#x27;</pre><pre>Collecting openpyxl
  Downloading openpyxl-3.1.5-py2.py3-none-any.whl.metadata (2.5 kB)
Collecting et-xmlfile (from openpyxl)
  Downloading et_xmlfile-2.0.0-py3-none-any.whl.metadata (2.7 kB)
Downloading openpyxl-3.1.5-py2.py3-none-any.whl (250 kB)
Downloading et_xmlfile-2.0.0-py3-none-any.whl (18 kB)
Installing collected packages: et-xmlfile, openpyxl

Successfully installed et-xmlfile-2.0.0 openpyxl-3.1.5

[notice] A new release of pip is available: 25.1.1 -&gt; 26.3.1
[notice] To update, run: python3 -m pip install --upgrade pip
</pre></details>

<details><summary>Ход работы</summary><p>Теперь посмотрю на структуру листов и содержимое таблицы.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
xl=pd.ExcelFile(p)
print(&quot;SHEETS:&quot;, xl.sheet_names)
for s in xl.sheet_names:
    df=pd.read_excel(p, sheet_name=s, header=None, nrows=8)
    print(&quot;\n=====&quot;,s,&quot;shape preview 8 rows =====&quot;)
    print(df.to_string(max_cols=30))
PY&#x27;</pre><pre>SHEETS: [&#x27;Legend&#x27;, &#x27;Binding_data&#x27;, &#x27;Filters&#x27;]

===== Legend shape preview 8 rows =====
                     0                                                                                                                                                 1
0  LIBRARY DESCRIPTION                                                                                                                                               NaN
1                  NaN                                                                                                                                               NaN
2           Sublibrary                                                                                                                                       Description
3                   Ia                                                                                                                                   Single mutants*
4                   Ib                                                                                                                                    Double mutants
5                   Ic                                  Randomized sequences downstream from the UGUA core (PUM2: residues 5–8; Puf4: residues 5–9; Puf5: residues 5–10)
6                 Id_i                      Variants of residues upstream (positions –3 to –1) from the PUM2 consensus and upstream from UGUA core variants (UAUA, ACAC)
7                Id_ii  Variants of residues flanking the PUM2, Puf4, Puf5 consensus (positions –2, –1, +1, +2) and flanking the UAUA and ACAC variants of the UGUA core

===== Binding_data shape preview 8 rows =====
    0        1                                                 2                     3         4                         5                         6           7           8        9           10           11          12        13              14  ...                        32                  33                        34                   35                    36                     37                           38                      39                       40                    41                   42                      43  44  45                                                                                                                   46
0  NaN  Library                                              Name              Sequence  Scaffold  Scaffold_5prime_Sequence  Scaffold_3prime_Sequence  PUF_ENTIRE  PUF_KERNEL  PUF_CAP    PUF_HEAD  PUF_ABDOMEN    PUF_FEET  PUF_TAIL  PUF_KERNEL_SEQ  ...  PUM2_number_clusters_37C  PUM1_dG [kcal/mol]  PUM1_dG_error [kcal/mol]  PUM1_ddG [kcal/mol]  PUM1_number_clusters  mutPUM1_dG [kcal/mol]  mutPUM1_dG_error [kcal/mol]  mutPUM1_ddG [kcal/mol]  mutPUM1_number_clusters  Accessible_sequence*  ddG_pred [kcal/mol]  ddG_pred_6U [kcal/mol] NaN NaN  * Sequence that was used in global fitting analysis; excludes the stem region of scaffolds S2a,b (see STAR Methods)
1  0.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[T7C]_T3.1  TCTCTTTGTATACATCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1        H3.1         A3.1  F3.1_[T7C]      T3.1        TGTATACA  ...                        52               -9.76                     0.291                 2.54                    54                 -8.744                        0.355                   2.606                       49  TCTCTTTGTATACATCTCTT                1.682                   1.828 NaN NaN                                                                                                                  NaN
2  1.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[T7A]_T3.1  TCTCTTTGTATAAATCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1        H3.1         A3.1  F3.1_[T7A]      T3.1        TGTATAAA  ...                        37             -10.749                     0.272                1.551                    33                 -9.187                        0.374                   2.163                       26  TCTCTTTGTATAAATCTCTT                1.458                   1.499 NaN NaN                                                                                                                  NaN
3  2.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[A8G]_T3.1  TCTCTTTGTATATGTCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1        H3.1         A3.1  F3.1_[A8G]      T3.1        TGTATATG  ...                        90             -11.048                     0.269                1.252                    75                 -9.789                        0.376                   1.561                       83  TCTCTTTGTATATGTCTCTT                1.491                   1.433 NaN NaN                                                                                                                  NaN
4  3.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[A8C]_T3.1  TCTCTTTGTATATCTCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1        H3.1         A3.1  F3.1_[A8C]      T3.1        TGTATATC  ...                        85             -10.931                      0.27                1.369                    60                 -9.494                        0.291                   1.856                       83  TCTCTTTGTATATCTCTCTT                1.539                   1.499 NaN NaN                                                                                                                  NaN
5  4.0       Ic  Ic_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[A8T]_T3.1  TCTCTTTGTATATTTCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1        H3.1         A3.1  F3.1_[A8T]      T3.1        TGTATATT  ...                        65              -11.53                     0.271                 0.77                    78                -10.685                        0.271                   0.665                       60  TCTCTTTGTATATTTCTCTT                0.974                   0.765 NaN NaN                                                                                                                  NaN
6  5.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_[T1G]_A3.1_F3.1_T3.1  TCTCTTGGTATATATCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1  H3.1_[T1G]         A3.1        F3.1      T3.1        GGTATATA  ...                        32              -9.072                     0.396                3.228                    33                 -7.451                        0.588                   3.899                       30  TCTCTTGGTATATATCTCTT                2.736                   2.752 NaN NaN                                                                                                                  NaN
7  6.0       Ia  Ia_S1a_P2E.1_K3.1_C3.1_H3.1_[T1C]_A3.1_F3.1_T3.1  TCTCTTCGTATATATCTCTT       S1a                    TCTCTT                    TCTCTT       P2E.1        K3.1     C3.1  H3.1_[T1C]         A3.1        F3.1      T3.1        CGTATATA  ...                        16             -10.187                     0.308                2.113                    21                 -8.561                        0.513                   2.789                       13  TCTCTTCGTATATATCTCTT                  2.7                    2.67 NaN NaN                                                                                                                  NaN

===== Filters shape preview 8 rows =====
                                                                                                                                                                0                                 1          2     3          4     5          6     7          8                               9          10    11         12    13         14    15         16               17         18   19         20   21         22   23         24
0  Summary of variants that were designed and that passed each criterion for inclusion in the final data set used for PUM2 model fitting. Related to STAR Methods.                               NaN        NaN   NaN        NaN   NaN        NaN   NaN        NaN                             NaN        NaN   NaN        NaN   NaN        NaN   NaN        NaN              NaN        NaN  NaN        NaN  NaN        NaN  NaN        NaN
1                                                                                                                                                              NaN                               NaN        NaN   NaN        NaN   NaN        NaN   NaN        NaN                             NaN        NaN   NaN        NaN   NaN        NaN   NaN        NaN              NaN        NaN  NaN        NaN  NaN        NaN  NaN        NaN
2                                                                                                                                                              NaN  I. Core motif sequence variants*        NaN   NaN        NaN   NaN        NaN   NaN        NaN  II. Flanking sequence variants        NaN   NaN        NaN   NaN        NaN   NaN        NaN  III. Insertions        NaN  NaN        NaN  NaN        NaN  NaN        NaN
3                                                                                                                                                              NaN                               S1a          %   S1b          %   S2a          %   S2b          %                             S1a          %   S1b          %   S2a          %   S2b          %              S1a          %  S1b          %  S2a          %  S2b          %
4                                                                                                                                                         Designed                              3169        100  1623        100  3169        100  1623        100                            2610        100  1310        100  2610        100  1310        100              557        100  313        100  557        100  313        100
5                                                                                                                                           Measured (≥5 clusters)                              3000  94.667087  1337  82.378312  2004  63.237614  1474   90.81947                            2401  91.992337  1081  82.519084  1866  71.494253   930  70.992366              500  89.766607  238  76.038339  419  75.224417  231  73.801917
6                                                                                                                                             ∆G &lt; –8.5 kcal/mol**                              2232  70.432313   873  53.789279  1594  50.299779  1193  73.505853                            1887  72.298851   782  59.694656  1546  59.233716   773  59.007634              493  88.509874  231  73.801917  418  75.044883  227  72.523962
7                                                                                                                                              95% CI &lt; 1 kcal/mol                              2210  69.738088   866  53.357979  1576  49.731777  1190   73.32101                            1882   72.10728   780  59.541985  1543  59.118774   770  58.778626              491  88.150808  230  73.482428  418  75.044883  226  72.204473
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Legend&#x27;&quot;&#x27;&quot;&#x27;, header=None)
pd.set_option(&#x27;&quot;&#x27;&quot;&#x27;display.max_colwidth&#x27;&quot;&#x27;&quot;&#x27;, None)
print(df.to_string())
PY&#x27;</pre><pre>                            0                                                                                                                                                     1                 2           3        4                 5           6        7                 8   9          10                            11                            12
0          LIBRARY DESCRIPTION                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
1                          NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
2                   Sublibrary                                                                                                                                           Description               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
3                           Ia                                                                                                                                       Single mutants*               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
4                           Ib                                                                                                                                        Double mutants               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
5                           Ic                                      Randomized sequences downstream from the UGUA core (PUM2: residues 5–8; Puf4: residues 5–9; Puf5: residues 5–10)               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
6                         Id_i                          Variants of residues upstream (positions –3 to –1) from the PUM2 consensus and upstream from UGUA core variants (UAUA, ACAC)               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
7                        Id_ii      Variants of residues flanking the PUM2, Puf4, Puf5 consensus (positions –2, –1, +1, +2) and flanking the UAUA and ACAC variants of the UGUA core               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
8                       Id_iii  Variants of residues flanking the PUM2, Puf4, Puf5 consensus (positions –3, –2, –1, +1, +2) and flanking the UAUA and ACAC variants of the UGUA core               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
9                           Ie                                                                                                                                            Insertions               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
10                         If                                                                                                Consensus sequences and UGUA core variants (UAUA, ACAC)               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
11                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
12                           *                                   All perturbations were applied to PUM2, Puf4 and Puf5 consensus motifs, unless otherwise noted; see also Figure S1B               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
13                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
14                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
15  SEQUENCE NAMING CONVENTION                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN  SCAFFOLDS                           NaN                           NaN
16                        Name                                                                                                                                                  Type          Sequence        Name     Type          Sequence        Name     Type          Sequence NaN       Name  Scaffold sequence 5ʹ of site  Scaffold sequence 3ʹ of site
17                 PUM2* (P2E)                                                                                                                                                   NaN               NaN  PUF4 (P4E)      NaN               NaN  PUF5 (P5E)      NaN               NaN NaN        S1a                        TCTCTT                        TCTCTT
18                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        S1b                        ACAAAC                        ACAAAC
19                        C3.1                                                                                                                                                   Cap               NaN        C4.1      Cap               NaN        C5.1      Cap               NaN NaN        S2a   TTTGATTAATATGATATCGTTCTTTCT   TTCTTTCTCGATATCATATTAATCTTT
20                        C3.2                                                                                                                                                   Cap                CT        C4.2      Cap                CT        C5.2      Cap                CT NaN        S2b       TTTGACAACTGATCGTTCTTTCT       TTCTTTCTCGATCAGTTGTCTTT
21                        C3.3                                                                                                                                                   Cap               TCT        C4.3      Cap               TCT        C5.3      Cap               TCT NaN        NaN                           NaN                           NaN
22                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
23                        H3.1                                                                                                                                                  Head              TGTA        H4.1     Head              TGTA        H5.1     Head              TGTA NaN        NaN                           NaN                           NaN
24                        H3.2                                                                                                                                                  Head              TATA        H4.2     Head              TATA        H5.2     Head              TATA NaN        NaN                           NaN                           NaN
25                        H3.3                                                                                                                                                  Head              ACAC        H4.3     Head              ACAC        H5.3     Head              ACAC NaN        NaN                           NaN                           NaN
26                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
27                        A3.1                                                                                                                                               Abdomen                TA        A4.1  Abdomen               TAT        A5.1  Abdomen               TTA NaN        NaN                           NaN                           NaN
28                        A3.2                                                                                                                                               Abdomen                AA        A4.2  Abdomen               TTT        A5.2  Abdomen               ATA NaN        NaN                           NaN                           NaN
29                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
30                        F3.1                                                                                                                                                  Feet                TA        F4.1     Feet                TA        F5.1     Feet               TTA NaN        NaN                           NaN                           NaN
31                        F3.2                                                                                                                                                  Feet                AA        F4.2     Feet                AA        F5.2     Feet               AAA NaN        NaN                           NaN                           NaN
32                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
33                        T3.1                                                                                                                                                  Tail               NaN        T4.1     Tail               NaN        T5.1     Tail               NaN NaN        NaN                           NaN                           NaN
34                        T3.2                                                                                                                                                  Tail                TA        T4.2     Tail                GT        T5.2     Tail                TA NaN        NaN                           NaN                           NaN
35                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
36                        K3.1                                                                                                                                                Kernel  H3.1, A3.1, F3.1        K4.1   Kernel  H4.1, A4.1, F4.1        K5.1   Kernel  H5.1, A5.1, F5.1 NaN        NaN                           NaN                           NaN
37                        K3.2                                                                                                                                                Kernel  H3.2, A3.1, F3.1        K4.2   Kernel  H4.2, A4.1, F4.1        K5.2   Kernel  H5.2, A5.1, F5.1 NaN        NaN                           NaN                           NaN
38                        K3.2                                                                                                                                                Kernel  H3.3, A3.1, F3.1        K4.2   Kernel  H4.3, A4.1, F4.1        K5.2   Kernel  H5.3, A5.1, F5.1 NaN        NaN                           NaN                           NaN
39                        K3.4                                                                                                                                                Kernel  H3.1, A3.2, F3.1        K4.4   Kernel  H4.1, A4.2, F4.1        K5.4   Kernel  H5.1, A5.2, F5.1 NaN        NaN                           NaN                           NaN
40                        K3.5                                                                                                                                                Kernel  H3.1, A3.2, F3.2        K4.5   Kernel  H4.1, A4.2, F4.2        K5.5   Kernel  H5.1, A5.2, F5.2 NaN        NaN                           NaN                           NaN
41                         NaN                                                                                                                                                   NaN               NaN         NaN      NaN               NaN         NaN      NaN               NaN NaN        NaN                           NaN                           NaN
42                       P2E.1                                                                                                                                                Entire  C3.1, K3.1, T3.1       P4E.1   Entire  C4.1, K4.1, T4.1       P5E.1   Entire  C5.1, K5.1, T5.1 NaN        NaN                           NaN                           NaN
43                       P2E.2                                                                                                                                                Entire  C3.2, K3.1, T3.2       P4E.2   Entire  C4.2, K4.1, T4.2       P5E.2   Entire  C5.2, K5.1, T5.2 NaN        NaN                           NaN                           NaN
44                       P2E.3                                                                                                                                                Entire  C3.2, K3.2, T3.2       P4E.3   Entire  C4.2, K4.2, T4.2       P5E.3   Entire  C5.2, K5.2, T5.2 NaN        NaN                           NaN                           NaN
45                       P2E.4                                                                                                                                                Entire  C3.2, K3.3, T3.2       P4E.4   Entire  C4.2, K4.3, T4.2       P5E.4   Entire  C5.2, K5.3, T5.2 NaN        NaN                           NaN                           NaN
46                       P2E.5                                                                                                                                                Entire  C3.3, K3.1, T3.2       P4E.5   Entire  C4.3, K4.1, T4.2       P5E.5   Entire  C5.3, K5.1, T5.2 NaN        NaN                           NaN                           NaN
47                       P2E.6                                                                                                                                                Entire  C3.3, K3.2, T3.2       P4E.6   Entire  C4.3, K4.2, T4.2       P5E.6   Entire  C5.3, K5.2, T5.2 NaN        NaN                           NaN                           NaN
48                       P2E.7                                                                                                                                                Entire  C3.3, K3.3, T3.2       P4E.7   Entire  C4.3, K4.3, T4.2       P5E.7   Entire  C5.3, K5.3, T5.2 NaN        NaN                           NaN                           NaN
49                       P2E.8                                                                                                                                                Entire  C3.3, K3.4, T3.2       P4E.8   Entire  C4.3, K4.4, T4.2       P5E.8   Entire  C5.3, K5.4, T5.2 NaN        NaN                           NaN                           NaN
50                       P2E.9                                                                                                                                                Entire  C3.3, K3.5, T3.2       P4E.9   Entire  C4.3, K4.5, T4.2       P5E.9   Entire  C5.3, K5.5, T5.2 NaN        NaN                           NaN                           NaN
51                      P2E.10                                                                                                                                                Entire  C3.2, K3.1, T3.1      P4E.10   Entire  C4.2, K4.1, T4.1      P5E.10   Entire  C5.2, K5.1, T5.1 NaN        NaN                           NaN                           NaN
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
print(&quot;SHAPE:&quot;, df.shape)
print(&quot;\nCOLUMNS (index: name | dtype | n_nonnull | nunique):&quot;)
for i,c in enumerate(df.columns):
    print(f&quot;{i:&gt;2} | {c!r} | {df[c].dtype} | {df[c].notna().sum()} | {df[c].nunique()}&quot;)
PY&#x27;</pre><pre>SHAPE: (5206, 47)

COLUMNS (index: name | dtype | n_nonnull | nunique):
 0 | &#x27;Unnamed: 0&#x27; | int64 | 5206 | 5206
 1 | &#x27;Library&#x27; | object | 5206 | 6
 2 | &#x27;Name&#x27; | object | 5206 | 5206
 3 | &#x27;Sequence&#x27; | object | 5206 | 5206
 4 | &#x27;Scaffold&#x27; | object | 5206 | 4
 5 | &#x27;Scaffold_5prime_Sequence&#x27; | object | 5206 | 4
 6 | &#x27;Scaffold_3prime_Sequence&#x27; | object | 5206 | 4
 7 | &#x27;PUF_ENTIRE&#x27; | object | 5206 | 27
 8 | &#x27;PUF_KERNEL&#x27; | object | 5206 | 15
 9 | &#x27;PUF_CAP&#x27; | object | 5206 | 139
10 | &#x27;PUF_HEAD&#x27; | object | 5206 | 360
11 | &#x27;PUF_ABDOMEN&#x27; | object | 5206 | 219
12 | &#x27;PUF_FEET&#x27; | object | 5206 | 201
13 | &#x27;PUF_TAIL&#x27; | object | 5206 | 51
14 | &#x27;PUF_KERNEL_SEQ&#x27; | object | 5206 | 2212
15 | &#x27;PUF_CAP_SEQ&#x27; | object | 2197 | 81
16 | &#x27;PUF_HEAD_SEQ&#x27; | object | 5206 | 137
17 | &#x27;PUF_ABDOMEN_SEQ&#x27; | object | 5206 | 158
18 | &#x27;PUF_FEET_SEQ&#x27; | object | 5206 | 144
19 | &#x27;PUF_TAIL_SEQ&#x27; | object | 2197 | 16
20 | &#x27;PUF_MUTATIONS&#x27; | int64 | 5206 | 7
21 | &#x27;PUF_INSERTIONS&#x27; | int64 | 5206 | 2
22 | &#x27;dG_fold_25C [kcal/mol]&#x27; | float64 | 5206 | 50
23 | &#x27;dG_fold_37C [kcal/mol]&#x27; | float64 | 3605 | 44
24 | &#x27;PUM2_dG_25C_mean [kcal/mol]&#x27; | float64 | 5206 | 3029
25 | &#x27;PUM2_dG_25C_error [kcal/mol]&#x27; | float64 | 5206 | 437
26 | &#x27;PUM2_ddG_25C [kcal/mol]&#x27; | float64 | 5206 | 3029
27 | &#x27;PUM2_number_clusters_25C_replicate1&#x27; | int64 | 5206 | 241
28 | &#x27;PUM2_number_clusters_25C_replicate2&#x27; | int64 | 5206 | 151
29 | &#x27;PUM2_dG_37C [kcal/mol]&#x27; | float64 | 3605 | 2051
30 | &#x27;PUM2_dG_37C_error [kcal/mol]&#x27; | float64 | 3605 | 550
31 | &#x27;PUM2_ddG_37C [kcal/mol]&#x27; | float64 | 3605 | 2051
32 | &#x27;PUM2_number_clusters_37C&#x27; | float64 | 3605 | 135
33 | &#x27;PUM1_dG [kcal/mol]&#x27; | float64 | 4918 | 2936
34 | &#x27;PUM1_dG_error [kcal/mol]&#x27; | float64 | 4918 | 590
35 | &#x27;PUM1_ddG [kcal/mol]&#x27; | float64 | 4918 | 2936
36 | &#x27;PUM1_number_clusters&#x27; | float64 | 4918 | 154
37 | &#x27;mutPUM1_dG [kcal/mol]&#x27; | float64 | 4792 | 2758
38 | &#x27;mutPUM1_dG_error [kcal/mol]&#x27; | float64 | 4792 | 670
39 | &#x27;mutPUM1_ddG [kcal/mol]&#x27; | float64 | 4792 | 2758
40 | &#x27;mutPUM1_number_clusters&#x27; | float64 | 4792 | 152
41 | &#x27;Accessible_sequence*&#x27; | object | 5206 | 4807
42 | &#x27;ddG_pred [kcal/mol]&#x27; | float64 | 5206 | 2347
43 | &#x27;ddG_pred_6U [kcal/mol]&#x27; | float64 | 4792 | 2352
44 | &#x27;Unnamed: 44&#x27; | float64 | 0 | 0
45 | &#x27;Unnamed: 45&#x27; | float64 | 0 | 0
46 | &#x27;* Sequence that was used in global fitting analysis; excludes the stem region of scaffolds S2a,b (see STAR Methods)&#x27; | float64 | 0 | 0
</pre></details>

<details><summary>Ход работы</summary><p>Данные — 5206 конструктов с измеренными энергиями. Изучу распределения и структуру полей, а также найду первоисточник по PII файла.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
print(&quot;Library counts:\n&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;].value_counts(dropna=False).to_string())
print(&quot;\nScaffold counts:\n&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;Scaffold&#x27;&quot;&#x27;&quot;&#x27;].value_counts(dropna=False).to_string())
print(&quot;\nScaffold seqs:&quot;)
print(df.groupby(&#x27;&quot;&#x27;&quot;&#x27;Scaffold&#x27;&quot;&#x27;&quot;&#x27;)[[&#x27;&quot;&#x27;&quot;&#x27;Scaffold_5prime_Sequence&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Scaffold_3prime_Sequence&#x27;&quot;&#x27;&quot;&#x27;]].agg(lambda x: x.iloc[0]).to_string())
print(&quot;\nPUF_MUTATIONS:&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;].value_counts().to_dict())
print(&quot;PUF_INSERTIONS:&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;].value_counts().to_dict())
print(&quot;\nExample rows per library:&quot;)
for lib,g in df.groupby(&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;):
    r=g.iloc[0]
    print(f&quot;\n[{lib}] n={len(g)}&quot;)
    for c in [&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Scaffold&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]:
        print(f&quot;  {c}: {r[c]}&quot;)
PY&#x27;</pre><pre>Library counts:
 Library
Id    1963
Ic    1567
Ib     890
Ie     693
Ia      83
If      10

Scaffold counts:
 Scaffold
S1a    3207
S2a     976
S2b     611
S1b     412

Scaffold seqs:
             Scaffold_5prime_Sequence     Scaffold_3prime_Sequence
Scaffold                                                          
S1a                            TCTCTT                       TCTCTT
S1b                            ACAAAC                       ACAAAC
S2a       TTTGATTAATATGATATCGTTCTTTCT  TTCTTTCTCGATATCATATTAATCTTT
S2b           TTTGACAACTGATCGTTCTTTCT      TTCTTTCTCGATCAGTTGTCTTT

PUF_MUTATIONS: {2: 1450, 3: 1238, 4: 970, 0: 712, 1: 425, 5: 323, 6: 88}
PUF_INSERTIONS: {0: 4513, 1: 693}

Example rows per library:

[Ia] n=83
  Name: Ia_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[T7C]_T3.1
  Sequence: TCTCTTTGTATACATCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P2E.1
  PUF_KERNEL: K3.1
  PUF_MUTATIONS: 1
  PUM2_ddG_25C [kcal/mol]: 2.345

[Ib] n=890
  Name: Ib_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[T7A]_[A8G]_T3.1
  Sequence: TCTCTTTGTATAAGTCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P2E.1
  PUF_KERNEL: K3.1
  PUF_MUTATIONS: 2
  PUM2_ddG_25C [kcal/mol]: 3.788

[Ic] n=1567
  Name: Ic_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[A8T]_T3.1
  Sequence: TCTCTTTGTATATTTCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P2E.1
  PUF_KERNEL: K3.1
  PUF_MUTATIONS: 1
  PUM2_ddG_25C [kcal/mol]: 0.905

[Id] n=1963
  Name: Id_ii_S1a_P2E.2_K3.1_C3.2_[C-2G]_[T-1C]_H3.1_A3.1_F3.1_T3.2
  Sequence: TCTCTTGCTGTATATATATCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P2E.2
  PUF_KERNEL: K3.1
  PUF_MUTATIONS: 2
  PUM2_ddG_25C [kcal/mol]: 0.468

[Ie] n=693
  Name: Ie_S1a_P4E.1_K4.1_C4.1_H4.1_[+4C]_A4.1_F4.1_T4.1
  Sequence: TCTCTTTGTACTATTATCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P4E.1
  PUF_KERNEL: K4.1
  PUF_MUTATIONS: 0
  PUM2_ddG_25C [kcal/mol]: 1.967

[If] n=10
  Name: If_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_T3.1
  Sequence: TCTCTTTGTATATATCTCTT
  Scaffold: S1a
  PUF_ENTIRE: P2E.1
  PUF_KERNEL: K3.1
  PUF_MUTATIONS: 0
  PUM2_ddG_25C [kcal/mol]: -0.01
</pre></details>

<details><summary>Ход работы</summary><p>Нашёл первоисточник: Molecular Cell 2019, «A Quantitative and Predictive Model for RNA Binding by Human Pumilio Proteins» (RNA-MaP). Теперь разберу словарь полей и статистики.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Legend&#x27;&quot;&#x27;&quot;&#x27;, header=None)
# print every non-empty cell grouped by row, columns 0..12
for i,row in df.iterrows():
    vals=[str(v) for v in row.tolist() if pd.notna(v)]
    if vals:
        print(i, &quot; | &quot;.join(vals))
PY&#x27;</pre><pre>0 LIBRARY DESCRIPTION
2 Sublibrary | Description
3 Ia | Single mutants*
4 Ib | Double mutants
5 Ic | Randomized sequences downstream from the UGUA core (PUM2: residues 5–8; Puf4: residues 5–9; Puf5: residues 5–10)
6 Id_i | Variants of residues upstream (positions –3 to –1) from the PUM2 consensus and upstream from UGUA core variants (UAUA, ACAC)
7 Id_ii | Variants of residues flanking the PUM2, Puf4, Puf5 consensus (positions –2, –1, +1, +2) and flanking the UAUA and ACAC variants of the UGUA core
8 Id_iii | Variants of residues flanking the PUM2, Puf4, Puf5 consensus (positions –3, –2, –1, +1, +2) and flanking the UAUA and ACAC variants of the UGUA core
9 Ie | Insertions
10 If  | Consensus sequences and UGUA core variants (UAUA, ACAC)
12 * | All perturbations were applied to PUM2, Puf4 and Puf5 consensus motifs, unless otherwise noted; see also Figure S1B
15 SEQUENCE NAMING CONVENTION | SCAFFOLDS
16 Name | Type | Sequence | Name | Type | Sequence | Name | Type | Sequence | Name | Scaffold sequence 5ʹ of site | Scaffold sequence 3ʹ of site
17 PUM2* (P2E) | PUF4 (P4E) | PUF5 (P5E) | S1a | TCTCTT | TCTCTT
18 S1b | ACAAAC | ACAAAC
19 C3.1 | Cap | C4.1 | Cap | C5.1 | Cap | S2a | TTTGATTAATATGATATCGTTCTTTCT | TTCTTTCTCGATATCATATTAATCTTT
20 C3.2 | Cap | CT | C4.2 | Cap | CT | C5.2 | Cap | CT | S2b | TTTGACAACTGATCGTTCTTTCT | TTCTTTCTCGATCAGTTGTCTTT
21 C3.3 | Cap | TCT | C4.3 | Cap | TCT | C5.3 | Cap | TCT
23 H3.1 | Head | TGTA | H4.1 | Head | TGTA | H5.1 | Head | TGTA
24 H3.2 | Head | TATA | H4.2 | Head | TATA | H5.2 | Head | TATA
25 H3.3 | Head | ACAC | H4.3 | Head | ACAC | H5.3 | Head | ACAC
27 A3.1 | Abdomen | TA | A4.1 | Abdomen | TAT | A5.1 | Abdomen | TTA
28 A3.2 | Abdomen | AA | A4.2 | Abdomen | TTT | A5.2 | Abdomen | ATA
30 F3.1 | Feet | TA | F4.1 | Feet | TA | F5.1 | Feet | TTA
31 F3.2 | Feet | AA | F4.2 | Feet | AA | F5.2 | Feet | AAA
33 T3.1 | Tail | T4.1 | Tail | T5.1 | Tail
34 T3.2 | Tail | TA | T4.2 | Tail | GT | T5.2 | Tail | TA
36 K3.1 | Kernel | H3.1, A3.1, F3.1 | K4.1 | Kernel | H4.1, A4.1, F4.1 | K5.1 | Kernel | H5.1, A5.1, F5.1
37 K3.2 | Kernel | H3.2, A3.1, F3.1 | K4.2 | Kernel | H4.2, A4.1, F4.1 | K5.2 | Kernel | H5.2, A5.1, F5.1
38 K3.2 | Kernel | H3.3, A3.1, F3.1 | K4.2 | Kernel | H4.3, A4.1, F4.1 | K5.2 | Kernel | H5.3, A5.1, F5.1
39 K3.4 | Kernel | H3.1, A3.2, F3.1 | K4.4 | Kernel | H4.1, A4.2, F4.1 | K5.4 | Kernel | H5.1, A5.2, F5.1
40 K3.5 | Kernel | H3.1, A3.2, F3.2 | K4.5 | Kernel | H4.1, A4.2, F4.2 | K5.5 | Kernel | H5.1, A5.2, F5.2
42 P2E.1 | Entire | C3.1, K3.1, T3.1 | P4E.1 | Entire | C4.1, K4.1, T4.1 | P5E.1 | Entire | C5.1, K5.1, T5.1
43 P2E.2 | Entire | C3.2, K3.1, T3.2 | P4E.2 | Entire | C4.2, K4.1, T4.2 | P5E.2 | Entire | C5.2, K5.1, T5.2
44 P2E.3 | Entire | C3.2, K3.2, T3.2 | P4E.3 | Entire | C4.2, K4.2, T4.2 | P5E.3 | Entire | C5.2, K5.2, T5.2
45 P2E.4 | Entire | C3.2, K3.3, T3.2 | P4E.4 | Entire | C4.2, K4.3, T4.2 | P5E.4 | Entire | C5.2, K5.3, T5.2
46 P2E.5 | Entire | C3.3, K3.1, T3.2 | P4E.5 | Entire | C4.3, K4.1, T4.2 | P5E.5 | Entire | C5.3, K5.1, T5.2
47 P2E.6 | Entire | C3.3, K3.2, T3.2 | P4E.6 | Entire | C4.3, K4.2, T4.2 | P5E.6 | Entire | C5.3, K5.2, T5.2
48 P2E.7 | Entire | C3.3, K3.3, T3.2 | P4E.7 | Entire | C4.3, K4.3, T4.2 | P5E.7 | Entire | C5.3, K5.3, T5.2
49 P2E.8 | Entire | C3.3, K3.4, T3.2 | P4E.8 | Entire | C4.3, K4.4, T4.2 | P5E.8 | Entire | C5.3, K5.4, T5.2
50 P2E.9 | Entire | C3.3, K3.5, T3.2 | P4E.9 | Entire | C4.3, K4.5, T4.2 | P5E.9 | Entire | C5.3, K5.5, T5.2
51 P2E.10 | Entire | C3.2, K3.1, T3.1 | P4E.10 | Entire | C4.2, K4.1, T4.1 | P5E.10 | Entire | C5.2, K5.1, T5.1
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df.columns=[str(c).strip() for c in df.columns]
print(&quot;seq length distribution:&quot;)
print(df[&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;].str.len().value_counts().sort_index().to_string())
print(&quot;\nAccessible_sequence length:&quot;)
print(df[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;].str.len().value_counts().sort_index().to_string())
num=[&#x27;&quot;&#x27;&quot;&#x27;dG_fold_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;dG_fold_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_25C_mean [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM1_dG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutPUM1_dG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutPUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred_6U [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]
print(&quot;\n&quot;, df[num].describe().T.to_string())
print(&quot;\nCorrelation (Pearson):&quot;)
print(df[[&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutPUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred_6U [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]].corr().round(3).to_string())
print(&quot;\nMissing pattern by library (% with PUM2_dG_37C):&quot;)
print(df.groupby(&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;).apply(lambda g: pd.Series({&#x27;&quot;&#x27;&quot;&#x27;n&#x27;&quot;&#x27;&quot;&#x27;:len(g),&#x27;&quot;&#x27;&quot;&#x27;has_37C&#x27;&quot;&#x27;&quot;&#x27;:g[&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;].notna().mean().round(3),&#x27;&quot;&#x27;&quot;&#x27;has_PUM1&#x27;&quot;&#x27;&quot;&#x27;:g[&#x27;&quot;&#x27;&quot;&#x27;PUM1_dG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;].notna().mean().round(3),&#x27;&quot;&#x27;&quot;&#x27;has_mutPUM1&#x27;&quot;&#x27;&quot;&#x27;:g[&#x27;&quot;&#x27;&quot;&#x27;mutPUM1_dG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;].notna().mean().round(3)}), include_groups=False).to_string())
PY&#x27;</pre><pre>seq length distribution:
Sequence
20    340
21    753
22    683
23     35
24    565
25    605
26    451
27    127
28     29
29     31
54     96
55    148
56     84
57      4
58    119
59     89
60     41
61     19
62    143
63    205
64    113
65      6
66    155
67    179
68    113
69     40
70     16
71     17

Accessible_sequence length:
Accessible_sequence*
20    340
21    753
22    683
23     35
24    799
25    952
26    648
27    137
28    303
29    299
30    154
31     59
32     21
33     23

                               count       mean       std     min       25%      50%      75%    max
dG_fold_25C [kcal/mol]       5206.0  -0.174232  0.138228  -0.490  -0.27000  -0.1400 -0.06000  0.000
dG_fold_37C [kcal/mol]       3605.0  -0.109492  0.091372  -0.430  -0.16000  -0.0800 -0.04000  0.000
PUM2_dG_25C_mean [kcal/mol]  5206.0 -10.811668  1.271777 -13.898 -11.66900 -10.7135 -9.74725 -8.831
PUM2_ddG_25C [kcal/mol]      5206.0   2.638332  1.271777  -0.448   1.78100   2.7365  3.70275  4.619
PUM2_dG_37C [kcal/mol]       3605.0  -9.785656  1.009310 -12.608 -10.30300  -9.5030 -8.99400 -8.504
PUM2_ddG_37C [kcal/mol]      3605.0   2.124344  1.009310  -0.698   1.60700   2.4070  2.91600  3.406
PUM1_dG [kcal/mol]           4918.0  -9.745592  1.239937 -13.017 -10.60375  -9.5600 -8.77825 -6.698
PUM1_ddG [kcal/mol]          4918.0   2.554408  1.239937  -0.717   1.69625   2.7400  3.52175  5.602
mutPUM1_dG [kcal/mol]        4792.0  -9.088154  1.197187 -12.112  -9.80500  -8.9690 -8.21750 -6.947
mutPUM1_ddG [kcal/mol]       4792.0   2.261846  1.197187  -0.762   1.54500   2.3810  3.13250  4.403
ddG_pred [kcal/mol]          5206.0   2.572320  1.264811  -0.121   1.72525   2.7320  3.52675  5.847
ddG_pred_6U [kcal/mol]       4792.0   2.110135  1.190744  -0.371   1.35500   2.1280  2.94600  5.807

Correlation (Pearson):
                         PUM2_ddG_25C [kcal/mol]  PUM2_ddG_37C [kcal/mol]  PUM1_ddG [kcal/mol]  mutPUM1_ddG [kcal/mol]  ddG_pred [kcal/mol]  ddG_pred_6U [kcal/mol]
PUM2_ddG_25C [kcal/mol]                    1.000                    0.946                0.979                   0.883                0.966                   0.894
PUM2_ddG_37C [kcal/mol]                    0.946                    1.000                0.939                   0.832                0.945                   0.843
PUM1_ddG [kcal/mol]                        0.979                    0.939                1.000                   0.878                0.961                   0.881
mutPUM1_ddG [kcal/mol]                     0.883                    0.832                0.878                   1.000                0.858                   0.921
ddG_pred [kcal/mol]                        0.966                    0.945                0.961                   0.858                1.000                   0.906
ddG_pred_6U [kcal/mol]                     0.894                    0.843                0.881                   0.921                0.906                   1.000

Missing pattern by library (% with PUM2_dG_37C):
              n  has_37C  has_PUM1  has_mutPUM1
Library                                        
Ia         83.0    0.759     0.952        0.940
Ib        890.0    0.513     0.937        0.883
Ic       1567.0    0.706     0.929        0.908
Id       1963.0    0.718     0.958        0.939
Ie        693.0    0.807     0.952        0.939
If         10.0    1.000     0.900        1.000
</pre></details>

<details><summary>Ход работы</summary><p>Проверю, как кодируются мутации и позиции сайта, чтобы корректно «перекодировать» таблицу.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].astype(str)
# checks
kernel_in_acc = df.apply(lambda r: str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]) in str(r[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]), axis=1)
print(&quot;kernel substring of accessible:&quot;, kernel_in_acc.mean())
krn = df[&#x27;&quot;&#x27;&quot;&#x27;PUF_HEAD_SEQ&#x27;&quot;&#x27;&quot;&#x27;].astype(str)+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ABDOMEN_SEQ&#x27;&quot;&#x27;&quot;&#x27;].astype(str)+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_FEET_SEQ&#x27;&quot;&#x27;&quot;&#x27;].astype(str)
print(&quot;kernel == head+abdomen+feet:&quot;, (krn==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]).mean())
ref=&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;
def ham(a,b):
    return sum(x!=y for x,y in zip(a,b))+abs(len(a)-len(b))
h=df.apply(lambda r: ham(str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]),ref),axis=1)
print(&quot;PUF_MUTATIONS == hamming(kernel,TGTATATA):&quot;, (h==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).mean())
print(pd.crosstab(h,df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).to_string())
# If rows
cols=[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_25C_mean [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]
print(&quot;\nIf rows:\n&quot;, df[df.Library==&#x27;&quot;&#x27;&quot;&#x27;If&#x27;&quot;&#x27;&quot;&#x27;][cols].to_string())
# reference dG guess for ddG: find min dG row
print(&quot;\nRows with most negative PUM2 dG 25C:&quot;)
print(df.nsmallest(3,&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_25C_mean [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;)[cols].to_string())
print(&quot;\nmin dG 25C:&quot;,df[&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_25C_mean [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;].min(), &quot;min ddG:&quot;,df[&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;].min())
print(&quot;dG range -&gt; ddG offset check:&quot;, (df[&#x27;&quot;&#x27;&quot;&#x27;PUM2_dG_25C_mean [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]-df[&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]).describe())
PY&#x27;</pre><pre>kernel substring of accessible: 1.0
kernel == head+abdomen+feet: 1.0
PUF_MUTATIONS == hamming(kernel,TGTATATA): 0.2614291202458702
PUF_MUTATIONS    0    1    2    3    4    5   6
row_0                                          
0               81   35   55  106   43    0   0
1                8  115   84  175   91    0   0
2                9   44  409   79   41    4   0
3               18   58  188  298  164   15   9
4               45   52  278  243  291  107  20
5               47   28  126  108  182  157  49
6               46   42  199  170  132   40  10
7               67    0   53    0    0    0   0
8              102    0    0    0    0    0   0
9               99   51   58   59   26    0   0
10             104    0    0    0    0    0   0
11              49    0    0    0    0    0   0
12              25    0    0    0    0    0   0
13               9    0    0    0    0    0   0
14               3    0    0    0    0    0   0

If rows:
                                             Name                                                            Sequence PUF_ENTIRE PUF_KERNEL_SEQ PUF_CAP_SEQ PUF_TAIL_SEQ  PUM2_dG_25C_mean [kcal/mol]  PUM2_ddG_25C [kcal/mol]  PUM2_dG_37C [kcal/mol]  ddG_pred [kcal/mol]
1247  If_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_T3.1                                                TCTCTTTGTATATATCTCTT      P2E.1       TGTATATA         NaN          NaN                      -13.460                   -0.010                 -11.816               -0.006
2425  If_S2b_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_T3.1              TTTGACAACTGATCGTTCTTTCTTGTATATATTCTTTCTCGATCAGTTGTCTTT      P2E.1       TGTATATA         NaN          NaN                      -13.419                    0.031                 -11.789               -0.015
3027  If_S1a_P2E.4_K3.3_C3.2_H3.3_A3.1_F3.1_T3.2                                            TCTCTTCTACACTATATATCTCTT      P2E.4       ACACTATA          CT           TA                       -9.961                    3.489                  -8.875                3.362
3146  If_S1a_P4E.2_K4.1_C4.2_H4.1_A4.1_F4.1_T4.2                                           TCTCTTCTTGTATATTAGTTCTCTT      P4E.2      TGTATATTA          CT           GT                      -12.999                    0.451                 -11.368                0.862
3287  If_S1a_P4E.3_K4.2_C4.2_H4.2_A4.1_F4.1_T4.2                                           TCTCTTCTTATATATTAGTTCTCTT      P4E.3      TATATATTA          CT           GT                      -11.217                    2.233                  -9.255                2.725
3611  If_S2a_P2E.2_K3.1_C3.2_H3.1_A3.1_F3.1_T3.2  TTTGATTAATATGATATCGTTCTTTCTCTTGTATATATATTCTTTCTCGATATCATATTAATCTTT      P2E.2       TGTATATA          CT           TA                      -13.454                   -0.004                 -11.729               -0.077
3715  If_S2a_P2E.4_K3.3_C3.2_H3.3_A3.1_F3.1_T3.2  TTTGATTAATATGATATCGTTCTTTCTCTACACTATATATTCTTTCTCGATATCATATTAATCTTT      P2E.4       ACACTATA          CT           TA                      -10.465                    2.985                  -8.696                2.870
4064  If_S1b_P4E.3_K4.2_C4.2_H4.2_A4.1_F4.1_T4.2                                           ACAAACCTTATATATTAGTACAAAC      P4E.3      TATATATTA          CT           GT                      -11.005                    2.445                  -9.367                2.735
4174  If_S2b_P2E.2_K3.1_C3.2_H3.1_A3.1_F3.1_T3.2          TTTGACAACTGATCGTTCTTTCTCTTGTATATATATTCTTTCTCGATCAGTTGTCTTT      P2E.2       TGTATATA          CT           TA                      -13.507                   -0.057                 -11.855               -0.077
4698  If_S1a_P5E.1_K5.1_C5.1_H5.1_A5.1_F5.1_T5.1                                              TCTCTTTGTATTATTATCTCTT      P5E.1     TGTATTATTA         NaN          NaN                      -11.792                    1.658                 -10.049                1.603

Rows with most negative PUM2 dG 25C:
                                                                   Name                      Sequence PUF_ENTIRE PUF_KERNEL_SEQ PUF_CAP_SEQ PUF_TAIL_SEQ  PUM2_dG_25C_mean [kcal/mol]  PUM2_ddG_25C [kcal/mol]  PUM2_dG_37C [kcal/mol]  ddG_pred [kcal/mol]
1630       Ic_S1a_P4E.1_K4.1_C4.1_H4.1_A4.1_[T5A]_F4.1_[T8A]_[A9G]_T4.1         TCTCTTTGTAAATAGTCTCTT      P4E.1      TGTAAATAG         NaN          NaN                      -13.898                   -0.448                 -12.583               -0.105
2715  Id_ii_S1a_P2E.2_K3.1_C3.2_[C-2T]_H3.1_A3.1_F3.1_T3.2_[T9G]_[A10T]      TCTCTTTTTGTATATAGTTCTCTT      P2E.2       TGTATATA          TT           GT                      -13.896                   -0.446                 -12.608               -0.082
4548               Ie_S1a_P2E.2_K3.1_C3.2_[+-1CCCT]_H3.1_A3.1_F3.1_T3.2  TCTCTTCTCCCTTGTATATATATCTCTT      P2E.2       TGTATATA      CTCCCT           TA                      -13.843                   -0.393                 -12.559               -0.075

min dG 25C: -13.898 min ddG: -0.448
dG range -&gt; ddG offset check: count    5.206000e+03
mean    -1.345000e+01
std      9.291265e-16
min     -1.345000e+01
25%     -1.345000e+01
50%     -1.345000e+01
75%     -1.345000e+01
max     -1.345000e+01
dtype: float64
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, re, collections
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;].str.extract(r&#x27;&quot;&#x27;&quot;&#x27;^([P])(\d)&#x27;&quot;&#x27;&quot;&#x27;)[1]
print(&quot;kernel length by family:&quot;)
print(df.assign(klen=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].str.len()).groupby([&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;])[&#x27;&quot;&#x27;&quot;&#x27;klen&#x27;&quot;&#x27;&quot;&#x27;].agg([&#x27;&quot;&#x27;&quot;&#x27;min&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;max&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;count&#x27;&quot;&#x27;&quot;&#x27;]).to_string())
refs={&#x27;&quot;&#x27;&quot;&#x27;2&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;4&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATATTA&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;5&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATTATTA&#x27;&quot;&#x27;&quot;&#x27;}
for f,ref in refs.items():
    sub=df[df.fam==f]
    h=sub[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].apply(lambda s: sum(a!=b for a,b in zip(s,ref))+abs(len(s)-len(ref)))
    print(f&quot;family P{f}: n={len(sub)}, PUF_MUTATIONS==hamming(kernel,{ref}) = {(h==sub[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).mean():.3f}&quot;)
# bracket tokens
toks=[]
for n in df[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;]:
    toks += re.findall(r&#x27;&quot;&#x27;&quot;&#x27;\[([^\]]+)\]&#x27;&quot;&#x27;&quot;&#x27;, n)
print(&quot;\nnum constructs with brackets:&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;].str.contains(r&#x27;&quot;&#x27;&quot;&#x27;\[&#x27;&quot;&#x27;&quot;&#x27;).sum())
print(&quot;token patterns (top 40):&quot;)
for t,c in collections.Counter(toks).most_common(40):
    print(f&quot;  {t!r}: {c}&quot;)
# classify token shapes
pat=collections.Counter()
for t in toks:
    if re.fullmatch(r&#x27;&quot;&#x27;&quot;&#x27;[ACGT]\d+[ACGT]&#x27;&quot;&#x27;&quot;&#x27;, t): pat[&#x27;&quot;&#x27;&quot;&#x27;sub&#x27;&quot;&#x27;&quot;&#x27;]+=1
    elif re.fullmatch(r&#x27;&quot;&#x27;&quot;&#x27;[-+]\d+[ACGT]+&#x27;&quot;&#x27;&quot;&#x27;, t): pat[&#x27;&quot;&#x27;&quot;&#x27;flank_sub_or_ins&#x27;&quot;&#x27;&quot;&#x27;]+=1
    elif re.fullmatch(r&#x27;&quot;&#x27;&quot;&#x27;[+-]+\d+[ACGT]+&#x27;&quot;&#x27;&quot;&#x27;, t): pat[&#x27;&quot;&#x27;&quot;&#x27;insertion&#x27;&quot;&#x27;&quot;&#x27;]+=1
    else: pat[&#x27;&quot;&#x27;&quot;&#x27;other&#x27;&quot;&#x27;&quot;&#x27;]+=1; 
print(&quot;classification:&quot;, dict(pat))
print(&quot;other tokens:&quot;, [t for t in set(toks) if not re.fullmatch(r&#x27;&quot;&#x27;&quot;&#x27;[ACGT]\d+[ACGT]|[-+]\d+[ACGT]+|[+-]+\d+[ACGT]+&#x27;&quot;&#x27;&quot;&#x27;,t)][:50])
PY&#x27;</pre><pre>kernel length by family:
             min  max  count
fam Library                 
2   Ia         8    8     28
    Ib         8    8    284
    Ic         8    8    260
    Id         8    8    918
    Ie         8   13    227
    If         8    8      6
4   Ia         9    9     25
    Ib         9    9    308
    Ic         9    9    767
    Id         9    9    573
    Ie        10   14    209
    If         9    9      3
5   Ia        10   10     30
    Ib        10   10    298
    Ic        10   10    540
    Id        10   10    472
    Ie        11   15    257
    If        10   10      1
family P2: n=1723, PUF_MUTATIONS==hamming(kernel,TGTATATA) = 0.436
family P4: n=1885, PUF_MUTATIONS==hamming(kernel,TGTATATTA) = 0.619
family P5: n=1598, PUF_MUTATIONS==hamming(kernel,TGTATTATTA) = 0.573

num constructs with brackets: 5187
token patterns (top 40):
  &#x27;T-1C&#x27;: 649
  &#x27;T5C&#x27;: 589
  &#x27;C-2T&#x27;: 530
  &#x27;T5A&#x27;: 504
  &#x27;A10T&#x27;: 486
  &#x27;C-2A&#x27;: 478
  &#x27;A10C&#x27;: 433
  &#x27;T8C&#x27;: 405
  &#x27;T-1A&#x27;: 402
  &#x27;T9C&#x27;: 382
  &#x27;A6T&#x27;: 371
  &#x27;A6C&#x27;: 368
  &#x27;T8A&#x27;: 357
  &#x27;T7C&#x27;: 355
  &#x27;T9A&#x27;: 353
  &#x27;A9T&#x27;: 311
  &#x27;T11A&#x27;: 302
  &#x27;C-2G&#x27;: 296
  &#x27;T7A&#x27;: 285
  &#x27;T11C&#x27;: 261
  &#x27;T8G&#x27;: 230
  &#x27;A7T&#x27;: 229
  &#x27;T-1G&#x27;: 226
  &#x27;A9C&#x27;: 217
  &#x27;A10G&#x27;: 207
  &#x27;T6C&#x27;: 197
  &#x27;A6G&#x27;: 193
  &#x27;T7G&#x27;: 193
  &#x27;T5G&#x27;: 186
  &#x27;G10T&#x27;: 179
  &#x27;G10A&#x27;: 179
  &#x27;A9G&#x27;: 175
  &#x27;A7C&#x27;: 173
  &#x27;T9G&#x27;: 171
  &#x27;T6A&#x27;: 165
  &#x27;A12T&#x27;: 154
  &#x27;G10C&#x27;: 148
  &#x27;A8T&#x27;: 134
  &#x27;A12C&#x27;: 124
  &#x27;G2T&#x27;: 108
classification: {&#x27;sub&#x27;: 10367, &#x27;flank_sub_or_ins&#x27;: 618, &#x27;other&#x27;: 2695, &#x27;insertion&#x27;: 75}
other tokens: [&#x27;C-2T&#x27;, &#x27;T-1C&#x27;, &#x27;C-2G&#x27;, &#x27;T-3A&#x27;, &#x27;T-1G&#x27;, &#x27;T-3C&#x27;, &#x27;T-1A&#x27;, &#x27;C-2A&#x27;, &#x27;T-3G&#x27;]
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
m=df[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;].astype(str)
# left/right flank lengths around kernel
def flank(r):
    s=str(r[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]); k=str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]); i=s.find(k)
    return pd.Series({&#x27;&quot;&#x27;&quot;&#x27;site_start&#x27;&quot;&#x27;&quot;&#x27;:i,&#x27;&quot;&#x27;&quot;&#x27;left_len&#x27;&quot;&#x27;&quot;&#x27;:i,&#x27;&quot;&#x27;&quot;&#x27;right_len&#x27;&quot;&#x27;&quot;&#x27;:len(s)-i-len(k)})
fl=df.apply(flank,axis=1)
print(fl.describe().to_string())
print(&quot;\nleft_len counts:\n&quot;,fl.left_len.value_counts().sort_index().head(20).to_string())
print(&quot;\nright_len counts:\n&quot;,fl.right_len.value_counts().sort_index().head(20).to_string())
print(&quot;\nAccessible seq vs Sequence differ count:&quot;, (df[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]!=df[&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;]).sum())
# where differ, examples
d=df[df[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]!=df[&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;]]
print(&quot;differ by library:\n&quot;, d[&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;].value_counts().to_string())
print(d[[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;Scaffold&#x27;&quot;&#x27;&quot;&#x27;]].head(3).to_string())
PY&#x27;</pre><pre>        site_start     left_len    right_len
count  5206.000000  5206.000000  5206.000000
mean      7.548022     7.548022     7.461007
std       1.551145     1.551145     1.376318
min       6.000000     6.000000     6.000000
25%       6.000000     6.000000     6.000000
50%       8.000000     8.000000     8.000000
75%       8.000000     8.000000     8.000000
max      15.000000    15.000000    12.000000

left_len counts:
 left_len
6     2134
7        2
8     2168
9      178
10     568
11      99
12      14
13      20
14      11
15      12

right_len counts:
 right_len
6     2120
8     2372
10     711
12       3

Accessible seq vs Sequence differ count: 1587
differ by library:
 Library
Id    604
Ic    395
Ib    353
Ie    205
Ia     26
If      4
                                                Name                                                        Sequence      Accessible_sequence* Scaffold
67  Ic_S2a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_[A8T]_T3.1  TTTGATTAATATGATATCGTTCTTTCTTGTATATTTTCTTTCTCGATATCATATTAATCTTT  TTCTTTCTTGTATATTTTCTTTCT      S2a
68  Ia_S2a_P2E.1_K3.1_C3.1_H3.1_[T1C]_A3.1_F3.1_T3.1  TTTGATTAATATGATATCGTTCTTTCTCGTATATATTCTTTCTCGATATCATATTAATCTTT  TTCTTTCTCGTATATATTCTTTCT      S2a
69  Ia_S2a_P2E.1_K3.1_C3.1_H3.1_[G2C]_A3.1_F3.1_T3.1  TTTGATTAATATGATATCGTTCTTTCTTCTATATATTCTTTCTCGATATCATATTAATCTTT  TTCTTTCTTCTATATATTCTTTCT      S2a
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, re, collections
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
print(&quot;Ie bracket tokens:&quot;)
for t,c in collections.Counter(re.findall(r&#x27;&quot;&#x27;&quot;&#x27;\[([^\]]+)\]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27; &#x27;&quot;&#x27;&quot;&#x27;.join(df[df.Library==&#x27;&quot;&#x27;&quot;&#x27;Ie&#x27;&quot;&#x27;&quot;&#x27;][&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;]))).most_common():
    print(f&quot;  {t!r}: {c}&quot;)
print(&quot;\nAll tokens containing &#x27;&quot;&#x27;&quot;&#x27;+&#x27;&quot;&#x27;&quot;&#x27; or starting with &#x27;&quot;&#x27;&quot;&#x27;-&#x27;&quot;&#x27;&quot;&#x27;:&quot;)
toks=collections.Counter(re.findall(r&#x27;&quot;&#x27;&quot;&#x27;\[([^\]]+)\]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27; &#x27;&quot;&#x27;&quot;&#x27;.join(df[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;])))
for t,c in sorted(toks.items()):
    if &#x27;&quot;&#x27;&quot;&#x27;+&#x27;&quot;&#x27;&quot;&#x27; in t: print(f&quot;  {t!r}: {c}&quot;)
print(&quot;\nDistinct token shapes (letters/digits/signs):&quot;)
shapes=collections.Counter(re.sub(r&#x27;&quot;&#x27;&quot;&#x27;[ACGT]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;N&#x27;&quot;&#x27;&quot;&#x27;,re.sub(r&#x27;&quot;&#x27;&quot;&#x27;\d+&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;#&#x27;&quot;&#x27;&quot;&#x27;,t)) for t in toks)
print(shapes)
PY&#x27;</pre><pre>Ie bracket tokens:
  &#x27;+2CT&#x27;: 10
  &#x27;+2CCTCT&#x27;: 9
  &#x27;+1TC&#x27;: 9
  &#x27;+1CCTC&#x27;: 8
  &#x27;+1CCCT&#x27;: 8
  &#x27;+2CCTC&#x27;: 8
  &#x27;+1CCT&#x27;: 7
  &#x27;+1CTCTC&#x27;: 7
  &#x27;+1CCTCT&#x27;: 7
  &#x27;+2CTC&#x27;: 7
  &#x27;+3CCTC&#x27;: 7
  &#x27;+3CCCTT&#x27;: 7
  &#x27;+1CTT&#x27;: 7
  &#x27;+2CTT&#x27;: 7
  &#x27;+1TT&#x27;: 6
  &#x27;+1TTT&#x27;: 6
  &#x27;+1TCT&#x27;: 6
  &#x27;+1CTCT&#x27;: 6
  &#x27;+1TCC&#x27;: 6
  &#x27;+1TTCCT&#x27;: 6
  &#x27;+1CCCTT&#x27;: 6
  &#x27;+2CCCT&#x27;: 6
  &#x27;+2CTCTC&#x27;: 6
  &#x27;+2CCCTT&#x27;: 6
  &#x27;+3CCC&#x27;: 6
  &#x27;+8CTCTC&#x27;: 6
  &#x27;+8T&#x27;: 5
  &#x27;+1CCC&#x27;: 5
  &#x27;+1CTC&#x27;: 5
  &#x27;+1TCTC&#x27;: 5
  &#x27;+1TTCC&#x27;: 5
  &#x27;+1TCTCT&#x27;: 5
  &#x27;+2C&#x27;: 5
  &#x27;+2CC&#x27;: 5
  &#x27;+2CCT&#x27;: 5
  &#x27;+2TCC&#x27;: 5
  &#x27;+2CTCT&#x27;: 5
  &#x27;+8TC&#x27;: 5
  &#x27;+8CCC&#x27;: 5
  &#x27;+8CCCT&#x27;: 5
  &#x27;+1TTC&#x27;: 5
  &#x27;+2TCTCT&#x27;: 5
  &#x27;+9CCT&#x27;: 5
  &#x27;+9CCTCT&#x27;: 5
  &#x27;+1CT&#x27;: 4
  &#x27;+2TC&#x27;: 4
  &#x27;+2CCC&#x27;: 4
  &#x27;+2TCTC&#x27;: 4
  &#x27;+2TTCC&#x27;: 4
  &#x27;+3C&#x27;: 4
  &#x27;+3CCCT&#x27;: 4
  &#x27;+3CCTCT&#x27;: 4
  &#x27;+4CCTC&#x27;: 4
  &#x27;+4CCTCT&#x27;: 4
  &#x27;+7CCC&#x27;: 4
  &#x27;+7CTCTC&#x27;: 4
  &#x27;+8CC&#x27;: 4
  &#x27;+8TTC&#x27;: 4
  &#x27;+8TCTC&#x27;: 4
  &#x27;+8CCTC&#x27;: 4
  &#x27;+8TTCC&#x27;: 4
  &#x27;+8CCCTT&#x27;: 4
  &#x27;+1T&#x27;: 4
  &#x27;+9TTCC&#x27;: 4
  &#x27;+9TTCCT&#x27;: 4
  &#x27;+9CCCTT&#x27;: 4
  &#x27;+4C&#x27;: 3
  &#x27;+-2C&#x27;: 3
  &#x27;+-2CCC&#x27;: 3
  &#x27;+-2TTCC&#x27;: 3
  &#x27;+-2CCCTT&#x27;: 3
  &#x27;+-1CC&#x27;: 3
  &#x27;+-1CCC&#x27;: 3
  &#x27;+-1CCTC&#x27;: 3
  &#x27;+-1CCCT&#x27;: 3
  &#x27;+-1CTCTC&#x27;: 3
  &#x27;+-1CCTCT&#x27;: 3
  &#x27;+1CC&#x27;: 3
  &#x27;+2TT&#x27;: 3
  &#x27;+3TCT&#x27;: 3
  &#x27;+3CC&#x27;: 3
  &#x27;+3TC&#x27;: 3
  &#x27;+3TCC&#x27;: 3
  &#x27;+3TTCC&#x27;: 3
  &#x27;+3TCTCT&#x27;: 3
  &#x27;+3TTCCT&#x27;: 3
  &#x27;+4CCT&#x27;: 3
  &#x27;+4CTC&#x27;: 3
  &#x27;+4CCCTT&#x27;: 3
  &#x27;+8CCT&#x27;: 3
  &#x27;+8CTC&#x27;: 3
  &#x27;+8TCTCT&#x27;: 3
  &#x27;+8TTCCT&#x27;: 3
  &#x27;+2TCT&#x27;: 3
  &#x27;+3CTCT&#x27;: 3
  &#x27;+3CTC&#x27;: 3
  &#x27;+3CTCTC&#x27;: 3
  &#x27;+5CCC&#x27;: 3
  &#x27;+5CCCTT&#x27;: 3
  &#x27;+6CCC&#x27;: 3
  &#x27;+6TCTCT&#x27;: 3
  &#x27;+9CCC&#x27;: 3
  &#x27;+9TTC&#x27;: 3
  &#x27;+9TCTC&#x27;: 3
  &#x27;+9TCTCT&#x27;: 3
  &#x27;+1C&#x27;: 3
  &#x27;+6C&#x27;: 2
  &#x27;+-2T&#x27;: 2
  &#x27;+-2CC&#x27;: 2
  &#x27;+-2CTC&#x27;: 2
  &#x27;+-2TCC&#x27;: 2
  &#x27;+-2TCT&#x27;: 2
  &#x27;+-2CTCT&#x27;: 2
  &#x27;+-2CCTC&#x27;: 2
  &#x27;+-2CCCT&#x27;: 2
  &#x27;+-2TCTCT&#x27;: 2
  &#x27;+-2TTCCT&#x27;: 2
  &#x27;+-1TTCC&#x27;: 2
  &#x27;+-1TCTCT&#x27;: 2
  &#x27;+-1TTCCT&#x27;: 2
  &#x27;+-1CCCTT&#x27;: 2
  &#x27;+2T&#x27;: 2
  &#x27;+3CTT&#x27;: 2
  &#x27;+3TTC&#x27;: 2
  &#x27;+4CC&#x27;: 2
  &#x27;+4CT&#x27;: 2
  &#x27;+4CCC&#x27;: 2
  &#x27;+4CTT&#x27;: 2
  &#x27;+4CTCT&#x27;: 2
  &#x27;+5C&#x27;: 2
  &#x27;+5CC&#x27;: 2
  &#x27;+7C&#x27;: 2
  &#x27;+7TC&#x27;: 2
  &#x27;+7TCC&#x27;: 2
  &#x27;+7TTC&#x27;: 2
  &#x27;+8C&#x27;: 2
  &#x27;+8CT&#x27;: 2
  &#x27;+8TCC&#x27;: 2
  &#x27;+8CTT&#x27;: 2
  &#x27;+8TTT&#x27;: 2
  &#x27;+3TTT&#x27;: 2
  &#x27;+2TTCCT&#x27;: 2
  &#x27;+3TCTC&#x27;: 2
  &#x27;+4TT&#x27;: 2
  &#x27;+4TCC&#x27;: 2
  &#x27;+5CTC&#x27;: 2
  &#x27;+5TCC&#x27;: 2
  &#x27;+4CCCT&#x27;: 2
  &#x27;+4TTCCT&#x27;: 2
  &#x27;+6CTC&#x27;: 2
  &#x27;+5CCTC&#x27;: 2
  &#x27;+5TTCC&#x27;: 2
  &#x27;+7CT&#x27;: 2
  &#x27;+7TT&#x27;: 2
  &#x27;+7CCT&#x27;: 2
  &#x27;+6TTC&#x27;: 2
  &#x27;+6TCT&#x27;: 2
  &#x27;+6TCTC&#x27;: 2
  &#x27;+6CCTC&#x27;: 2
  &#x27;+6TTCC&#x27;: 2
  &#x27;+6CCCT&#x27;: 2
  &#x27;+6CTCTC&#x27;: 2
  &#x27;+6CCTCT&#x27;: 2
  &#x27;+6CCCTT&#x27;: 2
  &#x27;+7CC&#x27;: 2
  &#x27;+7CCTC&#x27;: 2
  &#x27;+7TTCC&#x27;: 2
  &#x27;+7CCCT&#x27;: 2
  &#x27;+7CCTCT&#x27;: 2
  &#x27;+7TTCCT&#x27;: 2
  &#x27;+8CCTCT&#x27;: 2
  &#x27;+9C&#x27;: 2
  &#x27;+9CTC&#x27;: 2
  &#x27;+9TCC&#x27;: 2
  &#x27;+3CCT&#x27;: 2
  &#x27;+5CTCTC&#x27;: 2
  &#x27;+7TCTC&#x27;: 2
  &#x27;+10TCC&#x27;: 2
  &#x27;+3CT&#x27;: 2
  &#x27;+6T&#x27;: 1
  &#x27;+-2CT&#x27;: 1
  &#x27;+-2TC&#x27;: 1
  &#x27;+-1TCT&#x27;: 1
  &#x27;+-2CTT&#x27;: 1
  &#x27;+-2TCTC&#x27;: 1
  &#x27;+-2CTCTC&#x27;: 1
  &#x27;+-1CTC&#x27;: 1
  &#x27;+2TTT&#x27;: 1
  &#x27;+5T&#x27;: 1
  &#x27;+5CT&#x27;: 1
  &#x27;+4CTCTC&#x27;: 1
  &#x27;+7CTC&#x27;: 1
  &#x27;+5TC&#x27;: 1
  &#x27;+4TCT&#x27;: 1
  &#x27;+4TCTC&#x27;: 1
  &#x27;+5TCTC&#x27;: 1
  &#x27;+6CC&#x27;: 1
  &#x27;+6CT&#x27;: 1
  &#x27;+6CCT&#x27;: 1
  &#x27;+6CTT&#x27;: 1
  &#x27;+7TTT&#x27;: 1
  &#x27;+6CTCT&#x27;: 1
  &#x27;+8CTCT&#x27;: 1
  &#x27;+9T&#x27;: 1
  &#x27;+9CC&#x27;: 1
  &#x27;+9CT&#x27;: 1
  &#x27;+9TC&#x27;: 1
  &#x27;+9TT&#x27;: 1
  &#x27;+9TCT&#x27;: 1
  &#x27;+9CTT&#x27;: 1
  &#x27;+9TTT&#x27;: 1
  &#x27;+9CTCT&#x27;: 1
  &#x27;+9CCTC&#x27;: 1
  &#x27;+9CTCTC&#x27;: 1
  &#x27;+5TCT&#x27;: 1
  &#x27;+5CTT&#x27;: 1
  &#x27;+6TTT&#x27;: 1
  &#x27;+4TCTCT&#x27;: 1
  &#x27;+5TTC&#x27;: 1
  &#x27;+5TCTCT&#x27;: 1
  &#x27;+5CCTCT&#x27;: 1
  &#x27;+5TTCCT&#x27;: 1
  &#x27;+6TTCCT&#x27;: 1
  &#x27;+8TCT&#x27;: 1
  &#x27;+7CTCT&#x27;: 1
  &#x27;+7TCTCT&#x27;: 1
  &#x27;+7CCCTT&#x27;: 1
  &#x27;+9CCCT&#x27;: 1
  &#x27;+10TC&#x27;: 1
  &#x27;+10TT&#x27;: 1
  &#x27;+10TTC&#x27;: 1
  &#x27;+10TCT&#x27;: 1
  &#x27;+10TTT&#x27;: 1
  &#x27;+10TCTC&#x27;: 1
  &#x27;+10TTCC&#x27;: 1
  &#x27;+10TCTCT&#x27;: 1
  &#x27;+-2CCT&#x27;: 1
  &#x27;+-1CTCT&#x27;: 1
  &#x27;+-2CCTCT&#x27;: 1
  &#x27;+4TTCC&#x27;: 1
  &#x27;+7CTT&#x27;: 1
  &#x27;+-1CT&#x27;: 1
  &#x27;+-1C&#x27;: 1
  &#x27;+-1TC&#x27;: 1
  &#x27;+-1TT&#x27;: 1
  &#x27;+-1CCT&#x27;: 1
  &#x27;+-1CTT&#x27;: 1
  &#x27;+-1TTT&#x27;: 1

All tokens containing &#x27;+&#x27; or starting with &#x27;-&#x27;:
  &#x27;+-1C&#x27;: 1
  &#x27;+-1CC&#x27;: 3
  &#x27;+-1CCC&#x27;: 3
  &#x27;+-1CCCT&#x27;: 3
  &#x27;+-1CCCTT&#x27;: 2
  &#x27;+-1CCT&#x27;: 1
  &#x27;+-1CCTC&#x27;: 3
  &#x27;+-1CCTCT&#x27;: 3
  &#x27;+-1CT&#x27;: 1
  &#x27;+-1CTC&#x27;: 1
  &#x27;+-1CTCT&#x27;: 1
  &#x27;+-1CTCTC&#x27;: 3
  &#x27;+-1CTT&#x27;: 1
  &#x27;+-1TC&#x27;: 1
  &#x27;+-1TCT&#x27;: 1
  &#x27;+-1TCTCT&#x27;: 2
  &#x27;+-1TT&#x27;: 1
  &#x27;+-1TTCC&#x27;: 2
  &#x27;+-1TTCCT&#x27;: 2
  &#x27;+-1TTT&#x27;: 1
  &#x27;+-2C&#x27;: 3
  &#x27;+-2CC&#x27;: 2
  &#x27;+-2CCC&#x27;: 3
  &#x27;+-2CCCT&#x27;: 2
  &#x27;+-2CCCTT&#x27;: 3
  &#x27;+-2CCT&#x27;: 1
  &#x27;+-2CCTC&#x27;: 2
  &#x27;+-2CCTCT&#x27;: 1
  &#x27;+-2CT&#x27;: 1
  &#x27;+-2CTC&#x27;: 2
  &#x27;+-2CTCT&#x27;: 2
  &#x27;+-2CTCTC&#x27;: 1
  &#x27;+-2CTT&#x27;: 1
  &#x27;+-2T&#x27;: 2
  &#x27;+-2TC&#x27;: 1
  &#x27;+-2TCC&#x27;: 2
  &#x27;+-2TCT&#x27;: 2
  &#x27;+-2TCTC&#x27;: 1
  &#x27;+-2TCTCT&#x27;: 2
  &#x27;+-2TTCC&#x27;: 3
  &#x27;+-2TTCCT&#x27;: 2
  &#x27;+10TC&#x27;: 1
  &#x27;+10TCC&#x27;: 2
  &#x27;+10TCT&#x27;: 1
  &#x27;+10TCTC&#x27;: 1
  &#x27;+10TCTCT&#x27;: 1
  &#x27;+10TT&#x27;: 1
  &#x27;+10TTC&#x27;: 1
  &#x27;+10TTCC&#x27;: 1
  &#x27;+10TTT&#x27;: 1
  &#x27;+1C&#x27;: 3
  &#x27;+1CC&#x27;: 3
  &#x27;+1CCC&#x27;: 5
  &#x27;+1CCCT&#x27;: 8
  &#x27;+1CCCTT&#x27;: 6
  &#x27;+1CCT&#x27;: 7
  &#x27;+1CCTC&#x27;: 8
  &#x27;+1CCTCT&#x27;: 7
  &#x27;+1CT&#x27;: 4
  &#x27;+1CTC&#x27;: 5
  &#x27;+1CTCT&#x27;: 6
  &#x27;+1CTCTC&#x27;: 7
  &#x27;+1CTT&#x27;: 7
  &#x27;+1T&#x27;: 4
  &#x27;+1TC&#x27;: 9
  &#x27;+1TCC&#x27;: 6
  &#x27;+1TCT&#x27;: 6
  &#x27;+1TCTC&#x27;: 5
  &#x27;+1TCTCT&#x27;: 5
  &#x27;+1TT&#x27;: 6
  &#x27;+1TTC&#x27;: 5
  &#x27;+1TTCC&#x27;: 5
  &#x27;+1TTCCT&#x27;: 6
  &#x27;+1TTT&#x27;: 6
  &#x27;+2C&#x27;: 5
  &#x27;+2CC&#x27;: 5
  &#x27;+2CCC&#x27;: 4
  &#x27;+2CCCT&#x27;: 6
  &#x27;+2CCCTT&#x27;: 6
  &#x27;+2CCT&#x27;: 5
  &#x27;+2CCTC&#x27;: 8
  &#x27;+2CCTCT&#x27;: 9
  &#x27;+2CT&#x27;: 10
  &#x27;+2CTC&#x27;: 7
  &#x27;+2CTCT&#x27;: 5
  &#x27;+2CTCTC&#x27;: 6
  &#x27;+2CTT&#x27;: 7
  &#x27;+2T&#x27;: 2
  &#x27;+2TC&#x27;: 4
  &#x27;+2TCC&#x27;: 5
  &#x27;+2TCT&#x27;: 3
  &#x27;+2TCTC&#x27;: 4
  &#x27;+2TCTCT&#x27;: 5
  &#x27;+2TT&#x27;: 3
  &#x27;+2TTCC&#x27;: 4
  &#x27;+2TTCCT&#x27;: 2
  &#x27;+2TTT&#x27;: 1
  &#x27;+3C&#x27;: 4
  &#x27;+3CC&#x27;: 3
  &#x27;+3CCC&#x27;: 6
  &#x27;+3CCCT&#x27;: 4
  &#x27;+3CCCTT&#x27;: 7
  &#x27;+3CCT&#x27;: 2
  &#x27;+3CCTC&#x27;: 7
  &#x27;+3CCTCT&#x27;: 4
  &#x27;+3CT&#x27;: 2
  &#x27;+3CTC&#x27;: 3
  &#x27;+3CTCT&#x27;: 3
  &#x27;+3CTCTC&#x27;: 3
  &#x27;+3CTT&#x27;: 2
  &#x27;+3TC&#x27;: 3
  &#x27;+3TCC&#x27;: 3
  &#x27;+3TCT&#x27;: 3
  &#x27;+3TCTC&#x27;: 2
  &#x27;+3TCTCT&#x27;: 3
  &#x27;+3TTC&#x27;: 2
  &#x27;+3TTCC&#x27;: 3
  &#x27;+3TTCCT&#x27;: 3
  &#x27;+3TTT&#x27;: 2
  &#x27;+4C&#x27;: 3
  &#x27;+4CC&#x27;: 2
  &#x27;+4CCC&#x27;: 2
  &#x27;+4CCCT&#x27;: 2
  &#x27;+4CCCTT&#x27;: 3
  &#x27;+4CCT&#x27;: 3
  &#x27;+4CCTC&#x27;: 4
  &#x27;+4CCTCT&#x27;: 4
  &#x27;+4CT&#x27;: 2
  &#x27;+4CTC&#x27;: 3
  &#x27;+4CTCT&#x27;: 2
  &#x27;+4CTCTC&#x27;: 1
  &#x27;+4CTT&#x27;: 2
  &#x27;+4TCC&#x27;: 2
  &#x27;+4TCT&#x27;: 1
  &#x27;+4TCTC&#x27;: 1
  &#x27;+4TCTCT&#x27;: 1
  &#x27;+4TT&#x27;: 2
  &#x27;+4TTCC&#x27;: 1
  &#x27;+4TTCCT&#x27;: 2
  &#x27;+5C&#x27;: 2
  &#x27;+5CC&#x27;: 2
  &#x27;+5CCC&#x27;: 3
  &#x27;+5CCCTT&#x27;: 3
  &#x27;+5CCTC&#x27;: 2
  &#x27;+5CCTCT&#x27;: 1
  &#x27;+5CT&#x27;: 1
  &#x27;+5CTC&#x27;: 2
  &#x27;+5CTCTC&#x27;: 2
  &#x27;+5CTT&#x27;: 1
  &#x27;+5T&#x27;: 1
  &#x27;+5TC&#x27;: 1
  &#x27;+5TCC&#x27;: 2
  &#x27;+5TCT&#x27;: 1
  &#x27;+5TCTC&#x27;: 1
  &#x27;+5TCTCT&#x27;: 1
  &#x27;+5TTC&#x27;: 1
  &#x27;+5TTCC&#x27;: 2
  &#x27;+5TTCCT&#x27;: 1
  &#x27;+6C&#x27;: 2
  &#x27;+6CC&#x27;: 1
  &#x27;+6CCC&#x27;: 3
  &#x27;+6CCCT&#x27;: 2
  &#x27;+6CCCTT&#x27;: 2
  &#x27;+6CCT&#x27;: 1
  &#x27;+6CCTC&#x27;: 2
  &#x27;+6CCTCT&#x27;: 2
  &#x27;+6CT&#x27;: 1
  &#x27;+6CTC&#x27;: 2
  &#x27;+6CTCT&#x27;: 1
  &#x27;+6CTCTC&#x27;: 2
  &#x27;+6CTT&#x27;: 1
  &#x27;+6T&#x27;: 1
  &#x27;+6TCT&#x27;: 2
  &#x27;+6TCTC&#x27;: 2
  &#x27;+6TCTCT&#x27;: 3
  &#x27;+6TTC&#x27;: 2
  &#x27;+6TTCC&#x27;: 2
  &#x27;+6TTCCT&#x27;: 1
  &#x27;+6TTT&#x27;: 1
  &#x27;+7C&#x27;: 2
  &#x27;+7CC&#x27;: 2
  &#x27;+7CCC&#x27;: 4
  &#x27;+7CCCT&#x27;: 2
  &#x27;+7CCCTT&#x27;: 1
  &#x27;+7CCT&#x27;: 2
  &#x27;+7CCTC&#x27;: 2
  &#x27;+7CCTCT&#x27;: 2
  &#x27;+7CT&#x27;: 2
  &#x27;+7CTC&#x27;: 1
  &#x27;+7CTCT&#x27;: 1
  &#x27;+7CTCTC&#x27;: 4
  &#x27;+7CTT&#x27;: 1
  &#x27;+7TC&#x27;: 2
  &#x27;+7TCC&#x27;: 2
  &#x27;+7TCTC&#x27;: 2
  &#x27;+7TCTCT&#x27;: 1
  &#x27;+7TT&#x27;: 2
  &#x27;+7TTC&#x27;: 2
  &#x27;+7TTCC&#x27;: 2
  &#x27;+7TTCCT&#x27;: 2
  &#x27;+7TTT&#x27;: 1
  &#x27;+8C&#x27;: 2
  &#x27;+8CC&#x27;: 4
  &#x27;+8CCC&#x27;: 5
  &#x27;+8CCCT&#x27;: 5
  &#x27;+8CCCTT&#x27;: 4
  &#x27;+8CCT&#x27;: 3
  &#x27;+8CCTC&#x27;: 4
  &#x27;+8CCTCT&#x27;: 2
  &#x27;+8CT&#x27;: 2
  &#x27;+8CTC&#x27;: 3
  &#x27;+8CTCT&#x27;: 1
  &#x27;+8CTCTC&#x27;: 6
  &#x27;+8CTT&#x27;: 2
  &#x27;+8T&#x27;: 5
  &#x27;+8TC&#x27;: 5
  &#x27;+8TCC&#x27;: 2
  &#x27;+8TCT&#x27;: 1
  &#x27;+8TCTC&#x27;: 4
  &#x27;+8TCTCT&#x27;: 3
  &#x27;+8TTC&#x27;: 4
  &#x27;+8TTCC&#x27;: 4
  &#x27;+8TTCCT&#x27;: 3
  &#x27;+8TTT&#x27;: 2
  &#x27;+9C&#x27;: 2
  &#x27;+9CC&#x27;: 1
  &#x27;+9CCC&#x27;: 3
  &#x27;+9CCCT&#x27;: 1
  &#x27;+9CCCTT&#x27;: 4
  &#x27;+9CCT&#x27;: 5
  &#x27;+9CCTC&#x27;: 1
  &#x27;+9CCTCT&#x27;: 5
  &#x27;+9CT&#x27;: 1
  &#x27;+9CTC&#x27;: 2
  &#x27;+9CTCT&#x27;: 1
  &#x27;+9CTCTC&#x27;: 1
  &#x27;+9CTT&#x27;: 1
  &#x27;+9T&#x27;: 1
  &#x27;+9TC&#x27;: 1
  &#x27;+9TCC&#x27;: 2
  &#x27;+9TCT&#x27;: 1
  &#x27;+9TCTC&#x27;: 3
  &#x27;+9TCTCT&#x27;: 3
  &#x27;+9TT&#x27;: 1
  &#x27;+9TTC&#x27;: 3
  &#x27;+9TTCC&#x27;: 4
  &#x27;+9TTCCT&#x27;: 4
  &#x27;+9TTT&#x27;: 1

Distinct token shapes (letters/digits/signs):
Counter({&#x27;+#NNN&#x27;: 69, &#x27;N#N&#x27;: 51, &#x27;+#NNNNN&#x27;: 46, &#x27;+#NNNN&#x27;: 45, &#x27;+#NN&#x27;: 32, &#x27;+#N&#x27;: 15, &#x27;+-#NNN&#x27;: 12, &#x27;+-#NNNNN&#x27;: 10, &#x27;N-#N&#x27;: 9, &#x27;+-#NNNN&#x27;: 9, &#x27;+-#NN&#x27;: 7, &#x27;+-#N&#x27;: 3})
</pre></details>

<details><summary>Ход работы</summary><p>Проверю метаданные публикации для корректной ссылки и наличие parquet.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -c &quot;import importlib.util as u; print(&#x27;&quot;&#x27;&quot;&#x27;pyarrow&#x27;&quot;&#x27;&quot;&#x27;, bool(u.find_spec(&#x27;&quot;&#x27;&quot;&#x27;pyarrow&#x27;&quot;&#x27;&quot;&#x27;))); print(&#x27;&quot;&#x27;&quot;&#x27;jupyter&#x27;&quot;&#x27;&quot;&#x27;, bool(u.find_spec(&#x27;&quot;&#x27;&quot;&#x27;jupyter&#x27;&quot;&#x27;&quot;&#x27;))); print(&#x27;&quot;&#x27;&quot;&#x27;nbformat&#x27;&quot;&#x27;&quot;&#x27;, bool(u.find_spec(&#x27;&quot;&#x27;&quot;&#x27;nbformat&#x27;&quot;&#x27;&quot;&#x27;))); print(&#x27;&quot;&#x27;&quot;&#x27;seaborn&#x27;&quot;&#x27;&quot;&#x27;, bool(u.find_spec(&#x27;&quot;&#x27;&quot;&#x27;seaborn&#x27;&quot;&#x27;&quot;&#x27;)))&quot;&#x27;</pre><pre>pyarrow False
jupyter True
nbformat True
seaborn True
</pre></details>

<details><summary>Ход работы</summary><p>Соберу финальные статистики для описания и проверю размер чистого PUM2-набора.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;].str.extract(r&#x27;&quot;&#x27;&quot;&#x27;^P(\d)&#x27;&quot;&#x27;&quot;&#x27;)[0]
df[&#x27;&quot;&#x27;&quot;&#x27;klen&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].str.len()
print(&quot;P2 kernel_len==8:&quot;, ((df.fam==&#x27;&quot;&#x27;&quot;&#x27;2&#x27;&quot;&#x27;&quot;&#x27;)&amp;(df.klen==8)).sum())
print(&quot;P2 all:&quot;, (df.fam==&#x27;&quot;&#x27;&quot;&#x27;2&#x27;&quot;&#x27;&quot;&#x27;).sum())
print(&quot;P2 by library/klen:\n&quot;, df[df.fam==&#x27;&quot;&#x27;&quot;&#x27;2&#x27;&quot;&#x27;&quot;&#x27;].groupby([&#x27;&quot;&#x27;&quot;&#x27;Library&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;klen&#x27;&quot;&#x27;&quot;&#x27;]).size().to_string())
# duplicates
print(&quot;\nduplicate rna sequences:&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;Sequence&#x27;&quot;&#x27;&quot;&#x27;].duplicated().sum())
print(&quot;duplicate accessible sequences:&quot;, df[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;].duplicated().sum())
# model accuracy
for tp in [&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_37C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;PUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutPUM1_ddG [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]:
    for pr in [&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred_6U [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]:
        s=df[[tp,pr]].dropna()
        r=np.corrcoef(s[tp],s[pr])[0,1]
        rmse=np.sqrt(((s[tp]-s[pr])**2).mean())
        print(f&quot;{tp[:18]:18s} vs {pr[:14]:14s}: n={len(s):4d} r={r:.4f} RMSE={rmse:.3f} MAE={np.abs(s[tp]-s[pr]).mean():.3f}&quot;)
# max |resid|
s=df[[&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]].dropna()
res=(s[&#x27;&quot;&#x27;&quot;&#x27;PUM2_ddG_25C [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;]-s[&#x27;&quot;&#x27;&quot;&#x27;ddG_pred [kcal/mol]&#x27;&quot;&#x27;&quot;&#x27;])
print(&quot;pred residual quantiles:&quot;, res.quantile([0,.01,.05,.5,.95,.99,1]).round(3).to_dict())
print(&quot;within 1 kcal/mol:&quot;, (res.abs()&lt;=1).mean())
# PUF_ENTIRE values
print(&quot;\nPUF_ENTIRE unique:&quot;, sorted(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;].unique()))
# flank availability
def fl(r):
    s=r[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]; k=r[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]; i=s.find(k)
    return pd.Series({&#x27;&quot;&#x27;&quot;&#x27;left&#x27;&quot;&#x27;&quot;&#x27;:i,&#x27;&quot;&#x27;&quot;&#x27;right&#x27;&quot;&#x27;&quot;&#x27;:len(s)-i-len(k)})
f=df.apply(fl,axis=1)
for n in [1,2,3]:
    print(f&quot;has left&gt;={n}: {(f.left&gt;=n).mean():.3f}  right&gt;={n}: {(f.right&gt;=n).mean():.3f}&quot;)
PY&#x27;</pre><pre>P2 kernel_len==8: 1571
P2 all: 1723
P2 by library/klen:
 Library  klen
Ia       8        28
Ib       8       284
Ic       8       260
Id       8       918
Ie       8        75
         9        15
         10       27
         11       46
         12       31
         13       33
If       8         6

duplicate rna sequences: 0
duplicate accessible sequences: 399
PUM2_ddG_25C [kcal vs ddG_pred [kcal: n=5206 r=0.9656 RMSE=0.339 MAE=0.254
PUM2_ddG_25C [kcal vs ddG_pred_6U [k: n=4792 r=0.8935 RMSE=0.760 MAE=0.566
PUM2_ddG_37C [kcal vs ddG_pred [kcal: n=3605 r=0.9454 RMSE=0.363 MAE=0.274
PUM2_ddG_37C [kcal vs ddG_pred_6U [k: n=3436 r=0.8430 RMSE=0.718 MAE=0.538
PUM1_ddG [kcal/mol vs ddG_pred [kcal: n=4918 r=0.9605 RMSE=0.352 MAE=0.272
PUM1_ddG [kcal/mol vs ddG_pred_6U [k: n=4644 r=0.8807 RMSE=0.735 MAE=0.538
mutPUM1_ddG [kcal/ vs ddG_pred [kcal: n=4792 r=0.8580 RMSE=0.717 MAE=0.543
mutPUM1_ddG [kcal/ vs ddG_pred_6U [k: n=4792 r=0.9208 RMSE=0.499 MAE=0.381
pred residual quantiles: {0.0: -1.589, 0.01: -0.707, 0.05: -0.421, 0.5: 0.034, 0.95: 0.641, 0.99: 1.003, 1.0: 1.847}
within 1 kcal/mol: 0.9886669227814061

PUF_ENTIRE unique: [&#x27;P2E.1&#x27;, &#x27;P2E.2&#x27;, &#x27;P2E.3&#x27;, &#x27;P2E.4&#x27;, &#x27;P2E.5&#x27;, &#x27;P2E.6&#x27;, &#x27;P2E.7&#x27;, &#x27;P2E.8&#x27;, &#x27;P2E.9&#x27;, &#x27;P4E.1&#x27;, &#x27;P4E.2&#x27;, &#x27;P4E.3&#x27;, &#x27;P4E.4&#x27;, &#x27;P4E.5&#x27;, &#x27;P4E.6&#x27;, &#x27;P4E.7&#x27;, &#x27;P4E.8&#x27;, &#x27;P4E.9&#x27;, &#x27;P5E.1&#x27;, &#x27;P5E.2&#x27;, &#x27;P5E.3&#x27;, &#x27;P5E.4&#x27;, &#x27;P5E.5&#x27;, &#x27;P5E.6&#x27;, &#x27;P5E.7&#x27;, &#x27;P5E.8&#x27;, &#x27;P5E.9&#x27;]
has left&gt;=1: 1.000  right&gt;=1: 1.000
has left&gt;=2: 1.000  right&gt;=2: 1.000
has left&gt;=3: 1.000  right&gt;=3: 1.000
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
prefix=df[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;].str.split(&#x27;&quot;&#x27;&quot;&#x27;_&#x27;&quot;&#x27;&quot;&#x27;).str[0]
print(prefix.value_counts().to_string())
print(&quot;\nmotif_seq substring accessible check below&quot;)
df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;); df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)
motif=df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]
print(&quot;motif in accessible:&quot;, motif.apply(lambda m: True).sum(), &quot;count check:&quot;, (motif.apply(lambda m: m in df.loc[motif==m,&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;].iloc[0]) if False else True))
print(&quot;motif substring of accessible:&quot;, df.apply(lambda r: (str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;]) if pd.notna(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;]) else &#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)+str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;])+(str(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]) if pd.notna(r[&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]) else &#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;) in str(r[&#x27;&quot;&#x27;&quot;&#x27;Accessible_sequence*&#x27;&quot;&#x27;&quot;&#x27;]), axis=1).mean())
PY&#x27;</pre><pre>Name
Id    1963
Ic    1567
Ib     890
Ie     693
Ia      83
If      10

motif_seq substring accessible check below
motif in accessible: 5206 count check: True
motif substring of accessible: 1.0
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
def design(n):
    t=n.split(&#x27;&quot;&#x27;&quot;&#x27;_&#x27;&quot;&#x27;&quot;&#x27;)
    return t[0]+(&#x27;&quot;&#x27;&quot;&#x27;_&#x27;&quot;&#x27;&quot;&#x27;+t[1] if t[0]==&#x27;&quot;&#x27;&quot;&#x27;Id&#x27;&quot;&#x27;&quot;&#x27; else &#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)
print(df[&#x27;&quot;&#x27;&quot;&#x27;Name&#x27;&quot;&#x27;&quot;&#x27;].apply(design).value_counts().to_string())
PY&#x27;</pre><pre>Name
Id_ii     1675
Ic        1567
Ib         890
Ie         693
Id_iii     186
Id_i       102
Ia          83
If          10
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;]=&#x27;&quot;&#x27;&quot;&#x27;P&#x27;&quot;&#x27;&quot;&#x27;+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;].str.extract(r&#x27;&quot;&#x27;&quot;&#x27;^P(\d)&#x27;&quot;&#x27;&quot;&#x27;)[0]
df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;); df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]
refmotif={&#x27;&quot;&#x27;&quot;&#x27;P2&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;P4&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATATTA&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;P5&#x27;&quot;&#x27;&quot;&#x27;:&#x27;&quot;&#x27;&quot;&#x27;TGTATTATTA&#x27;&quot;&#x27;&quot;&#x27;}
def ham(a,b): return sum(x!=y for x,y in zip(a,b))+abs(len(a)-len(b))
df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]=df.apply(lambda r: ham(r[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;],refmotif[r[&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;]]),axis=1)
print((df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).mean())
print(pd.crosstab(df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;],df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).to_string())
# Try kernel + cap/tail mut count separately; compare only when no insertion and lengths match
sub=df[(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;]==0)&amp;(df[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;].str.len()==df[&#x27;&quot;&#x27;&quot;&#x27;fam&#x27;&quot;&#x27;&quot;&#x27;].map(refmotif).str.len())]
print(&quot;no-insertion, same length match:&quot;, (sub[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]==sub[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).mean(), len(sub))
PY&#x27;</pre><pre>0.48962735305416827
PUF_MUTATIONS   0    1     2    3    4    5   6
h                                              
0               5    0     0    0    0    0   0
1               2  114     0    0    0    0   0
2               9    0  1016    0    0    0   0
3              22    0     0  454    0    0   0
4              44    0     1    3  549    0   0
5              77    4    27   57   40  323   0
6              82   23    71  128   73    0  88
7              53   18    48   89   60    0   0
8              67   27    54   92   84    0   0
9              61   50    53   87   47    0   0
10             64   85    74  117   50    0   0
11             56   51    26   67   25    0   0
12             30   36    44   70   25    0   0
13             30   17    36   74   17    0   0
14             51    0     0    0    0    0   0
15             41    0     0    0    0    0   0
16             15    0     0    0    0    0   0
17              3    0     0    0    0    0   0
no-insertion, same length match: 1.0 2543
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p=&#x27;&quot;&#x27;&quot;&#x27;data/1-s2.0-S1097276519302825-mmc4.xlsx&#x27;&quot;&#x27;&quot;&#x27;
df=pd.read_excel(p, sheet_name=&#x27;&quot;&#x27;&quot;&#x27;Binding_data&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_CAP_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;); df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_TAIL_SEQ&#x27;&quot;&#x27;&quot;&#x27;].fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)
df[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;cap&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;PUF_KERNEL_SEQ&#x27;&quot;&#x27;&quot;&#x27;]+df[&#x27;&quot;&#x27;&quot;&#x27;tail&#x27;&quot;&#x27;&quot;&#x27;]
mode=df.groupby(&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;)[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;].agg(lambda s: s.mode().iloc[0])
def ham(a,b): return sum(x!=y for x,y in zip(a,b))+abs(len(a)-len(b))
df[&#x27;&quot;&#x27;&quot;&#x27;ref&#x27;&quot;&#x27;&quot;&#x27;]=df[&#x27;&quot;&#x27;&quot;&#x27;PUF_ENTIRE&#x27;&quot;&#x27;&quot;&#x27;].map(mode)
df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]=df.apply(lambda r: ham(r[&#x27;&quot;&#x27;&quot;&#x27;motif&#x27;&quot;&#x27;&quot;&#x27;],r[&#x27;&quot;&#x27;&quot;&#x27;ref&#x27;&quot;&#x27;&quot;&#x27;]),axis=1)
print(&quot;all match:&quot;, (df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).mean())
print(&quot;no-insertion match:&quot;, ((df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;])&amp;(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;]==0)).sum()/(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;]==0).sum())
print(&quot;insertion match:&quot;, ((df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;]==df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;])&amp;(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;]==1)).sum()/(df[&#x27;&quot;&#x27;&quot;&#x27;PUF_INSERTIONS&#x27;&quot;&#x27;&quot;&#x27;]==1).sum())
print(pd.crosstab(df[&#x27;&quot;&#x27;&quot;&#x27;h&#x27;&quot;&#x27;&quot;&#x27;],df[&#x27;&quot;&#x27;&quot;&#x27;PUF_MUTATIONS&#x27;&quot;&#x27;&quot;&#x27;]).to_string())
PY&#x27;</pre><pre>all match: 0.19880906646177487
no-insertion match: 0.22845114114779524
insertion match: 0.005772005772005772
PUF_MUTATIONS    0    1    2    3    4    5   6
h                                              
0                4   29   26   13    7    0   0
1                4   42   57   65   30    0   0
2               17  148  277  190   92    0   0
3               24  150  408  323  156    0   0
4               29   37  627  282  234    0   0
5               58    0    0  277  206  122   0
6               73    0    0    0  202  185  33
7              105    0    0    0    0   16  55
8               78    0    0    0    0    0   0
9               68    0    0    0    0    0   0
10              85   19    0    0    0    0   0
11              73    0   55    0    0    0   0
12              51    0    0   88    0    0   0
13              34    0    0    0   43    0   0
14               9    0    0    0    0    0   0
</pre></details>

<details><summary>Ход работы</summary><p>План понятен. Пишу <code>AGENTS.md</code>, скрипт перекодирования и документацию, затем сгенерирую обработанные таблицы.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;mkdir -p src docs data/processed notebooks &amp;&amp; echo ok&#x27;</pre><pre>ok
</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-bd2c9468438e4435&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/AGENTS.md&quot;: {
      &quot;type&quot;: &quot;add&quot;,
      &quot;content&quot;: &quot;# AGENTS.md — проект PUM2 / RNA-MaP\n\n## 1. О проекте\n\nЭксплораторный анализ (EDA) и построение количественной модели энергии\nсвязывания человеческого РНК-связывающего белка **PUM2** с РНК по данным\nплатформы RNA-MaP.\n\n**Источник данных:** Jarmoskaite I. et al. *A Quantitative and Predictive Model\nfor RNA Binding by Human Pumilio Proteins.* Molecular Cell 74(5):966–981.e18\n(2019). DOI: `10.1016/j.molcel.2019.04.012`. Файл\n`data/1-s2.0-S1097276519302825-mmc4.xlsx` — supplementary `mmc4` к статье.\n\n**Цель:** получить мотив (позиционно-аддитивную модель `ΔΔG(последовательность)`)\nдля PUM2, проверить его качество и устойчивость, а затем использовать для\nпредсказания сродства и occupанcy сайтов.\n\n## 2. Структура репозитория\n\n```\ndata/\n  1-s2.0-...-mmc4.xlsx     # исходник, НЕ редактировать\n  processed/               # генерируемые таблицы, НЕ редактировать вручную\nsrc/\n  prepare_data.py          # перекодирование исходной таблицы\ndocs/\n  data_overview.md         # описание данных и словарь признаков\nnotebooks/                 # EDA и моделирование\nAGENTS.md\nREADME.md\nrequirements.txt\n```\n\n## 3. Контракт данных\n\n- Исходный `.xlsx` — единственный источник истины; он read-only.\n- Все производные таблицы создаются `python -m src.prepare_data` и\n  воспроизводимы из исходника.\n- Не удаляйте строки «на глаз». Пропуски и QC-флаги должны быть явными\n  колонками, а не молчаливым `dropna()`.\n- `construct_id` — исходный номер строки (0…5205); не переупорядочивайте его.\n\n## 4. Научные соглашения (важно)\n\n- Энергии — в `kcal/mol`.\n- `ΔG &lt; 0` — сильное связывание; более отрицательное значение = сильнее.\n- `ΔΔG` положительна для ослабления связывания. В таблице\n  `pum2_ddg_* = pum2_dg_* + 13.45`, то есть отсчёт от референсного\n  `ΔG_25C = −13.45 kcal/mol` (консенсус PUM2).\n- Основной температурный режим — **25 °C** (`pum2_ddg_25c`); 37 °C — вторичный\n  и имеет пропуски.\n- Последовательности записаны в **ДНК-алфавите** (`T`, не `U`).\n- Позиции сайта: отрицательные — upstream/cap, `1…L` — kernel (связываемый\n  регистр), `&gt; L` — downstream/tail. Для PUM2-модели используйте\n  `kernel_seq` длиной ровно 8 (`is_p2_register == True`).\n- `rna_sequence` содержит полный конструкт, включая стебель scaffold;\n  `accessible_sequence` — последовательность, реально использованная в\n  глобальном фите (без стебля). Для моделирования используйте\n  `accessible_sequence` / `kernel_seq`.\n- `puf_entire` (`P2E.*`, `P4E.*`, `P5E.*`) — это **РНК-мотив**, а не вариант\n  белка: P2E соответствует консенсусу PUM2, P4E/P5E — консенсусам Puf4/Puf5.\n- `ddg_pred` — предсказание модели статьи для PUM2 (25 °C);\n  `ddg_pred_6u` — альтернативное предсказание, лучше всего согласующееся с\n  `mutpum1_ddg`. Не используйте их как признаки при обучении собственной\n  модели на тех же данных — это утечка.\n\n## 5. Правила моделирования и валидации\n\n- Сначала EDA: распределения, пропуски, дубликаты, баланс sublibraries,\n  выбросы, корреляции между репликами/температурами.\n- Разделение train/test делать **с учётом scaffold и `accessible_sequence`**\n  (grouped/stratified split), иначе родственные последовательности утекут\n  между выборками.\n- В таблице 399 дубликатов `accessible_sequence` — при split и CV\n  группируйте по последовательности, а не по строке.\n- Для аддитивной энергетической модели используйте effect-coding относительно\n  консенсуса (`TGTATATA` для P2): на позицию оставляйте `k−1` индикатор,\n  чтобы не было коллинеарности с intercept.\n- Оценивайте модель по RMSE/MAE/R² на отложенной выборке и сравнивайте с\n  простыми baseline (консенсус, только длина kernel, модель статьи).\n- Учитывайте экспериментальную ошибку `pum2_dg_25c_err`; не переобучайтесь на\n  шум.\n- Фиксируйте seed (`0`) и версии пакетов.\n\n## 6. Команды\n\n```bash\npip install -r requirements.txt\npython -m src.prepare_data            # пересобрать data/processed/\npython -m src.prepare_data --check   # только валидация исходника\npytest -q                             # если/когда появятся тесты\n```\n\n## 7. Стиль кода\n\n- Python 3.11+, `pandas`/`numpy`, type hints и короткие docstring.\n- `snake_case` для колонок и функций, `PascalCase` для классов.\n- Пути — через `pathlib.Path`, не хардкодьте абсолютные пути.\n- Ноутбуки: один ноутбук = один вопрос; очищайте тяжёлые outputs перед\n  коммитом, выводы EDA сохраняйте в `docs/` или `data/processed/`.\n- Новые производные признаки добавляйте в `prepare_data.py`, а не вручную в\n  ноутбуке, если они нужны нескольким анализам.\n\n## 8. Чего нельзя делать\n\n- Менять/перезаписывать исходный `.xlsx`.\n- Молча отбрасывать строки, менять знак `ΔΔG` или единицы.\n- Обучать модель на `ddg_pred`/`ddg_pred_6u` или на целевых `ΔΔG` как на\n  признаках.\n- Делать случайный split по строкам без группировки по последовательности.\n- Коммитить большие бинарные артефакты и промежуточные модели без\n  необходимости.\n\n## 9. Definition of done для задачи\n\n- Изменения воспроизводимы одной командой.\n- Есть валидация инвариантов (kernel — подстрока, длины, пропуски, offset\n  `ΔΔG`).\n- Обновлены `docs/data_overview.md` и, при необходимости, `README.md`.\n- Для модели указаны метрики на честном отложенном split и ограничения.\n&quot;
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nA AGENTS.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-b99be099fe6edd9f&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/README.md&quot;: {
      &quot;type&quot;: &quot;delete&quot;,
      &quot;content&quot;: &quot;# GitHub Codespaces ♥️ Jupyter Notebooks\n\nWelcome to your shiny new codespace! We&#x27;ve got everything fired up and running for you to explore Python and Jupyter notebooks.\n\nYou&#x27;ve got a blank canvas to work on from a git perspective as well. There&#x27;s a single initial commit with what you&#x27;re seeing right now - where you go from here is up to you!\n\nEverything you do here is contained within this one codespace. There is no repository on GitHub yet. If and when you’re ready you can click \&quot;Publish Branch\&quot; and we’ll create your repository and push up your project. If you were just exploring then and have no further need for this code then you can simply delete your codespace and it&#x27;s gone forever.\n&quot;
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nD README.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-8c63a13e7dea88e1&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/README.md&quot;: {
      &quot;type&quot;: &quot;add&quot;,
      &quot;content&quot;: &quot;# PUM2 RNA-binding — EDA и модель энергии связывания\n\nПроект по анализу специфичности человеческого РНК-связывающего белка **PUM2**\nна данных RNA-MaP. Цель — исследовать ландшафт связывания и построить\nколичественную модель `ΔΔG` от последовательности РНК (мотив/энергетическую\nмодель).\n\n## Данные\n\nИсходник: `data/1-s2.0-S1097276519302825-mmc4.xlsx` — supplementary `mmc4` к\nработе:\n\n&gt; Jarmoskaite I., Denny S.K., Vaidyanathan P.P., et al. *A Quantitative and\n&gt; Predictive Model for RNA Binding by Human Pumilio Proteins.* Molecular Cell\n&gt; 74(5):966–981.e18 (2019). DOI: [10.1016/j.molcel.2019.04.012](https://doi.org/10.1016/j.molcel.2019.04.012)\n\nТаблица содержит 5 206 сконструированных РНК и измеренные равновесные\nэнергии связывания (`ΔG`, `ΔΔG`) для PUM2 (25 °C и 37 °C), PUM1 и mutPUM1.\nПодробное описание — в `docs/data_overview.md`.\n\n## Быстрый старт\n\n```bash\npip install -r requirements.txt\npython -m src.prepare_data\n```\n\nСкрипт читает `.xlsx`, валидирует инварианты и собирает\n`data/processed/pum2_binding.csv` (tidy-таблица) и\n`data/processed/pum2_p2_model.csv` (model-ready матрица для 8-нт регистра P2).\n\n```python\nimport pandas as pd\n\ndf = pd.read_csv(\&quot;data/processed/pum2_binding.csv\&quot;)\nprint(df.shape)\nprint(df[[\&quot;construct_name\&quot;, \&quot;kernel_seq\&quot;, \&quot;pum2_ddg_25c\&quot;]].head())\n```\n\n## Структура\n\n| Путь | Назначение |\n|---|---|\n| `data/` | исходные данные (read-only) |\n| `data/processed/` | воспроизводимые производные таблицы |\n| `src/prepare_data.py` | перекодирование и валидация |\n| `docs/data_overview.md` | описание листов, колонок и соглашений |\n| `notebooks/` | EDA и моделирование |\n\n## Дальнейшие шаги\n\n1. EDA: распределения `ΔΔG`, пропуски, баланс sublibraries, корреляции реплик.\n2. Позиционные частоты / sequence logo для 8-нт регистра PUM2.\n3. Аддитивная модель `ΔΔG = Σ β_{pos,base}` с effect-coding от консенсуса.\n4. Честная валидация с группировкой по последовательностям/scaffold.\n5. Сравнение с моделью статьи и анализ остатков.\n&quot;
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nA README.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Ход работы</summary><p>Теперь основной скрипт перекодирования с валидацией инвариантов.</p>
</details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-8a1b231e0646fabd&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/src/prepare_data.py&quot;: {
      &quot;type&quot;: &quot;add&quot;,
      &quot;content&quot;: &quot;\&quot;\&quot;\&quot;Recode the PUM2 RNA-MaP supplementary table into analysis-ready tables.\n\nThe source workbook contains three sheets:\n\n* ``Legend``      -- description of sublibraries and RNA sequence modules.\n* ``Binding_data`` -- 5,206 RNA constructs with measured binding energies.\n* ``Filters``     -- QC summary of variants that passed each criterion.\n\nThis module keeps the raw workbook untouched and writes:\n\n* ``pum2_binding.csv``            -- one tidy row per construct.\n* ``pum2_p2_model.csv``           -- model-ready matrix for the 8-nt PUM2 register.\n* ``library_summary.csv``         -- counts and missingness by design.\n* ``column_dictionary.csv``       -- machine-readable column descriptions.\n* ``model_metadata.json``         -- conventions for the model-ready matrix.\n\nRun with::\n\n    python -m src.prepare_data\n    python -m src.prepare_data --check\n\&quot;\&quot;\&quot;\n\nfrom __future__ import annotations\n\nimport argparse\nimport json\nimport re\nfrom pathlib import Path\n\nimport numpy as np\nimport pandas as pd\n\nROOT = Path(__file__).resolve().parents[1]\nDEFAULT_RAW = ROOT / \&quot;data\&quot; / \&quot;1-s2.0-S1097276519302825-mmc4.xlsx\&quot;\nDEFAULT_OUT = ROOT / \&quot;data\&quot; / \&quot;processed\&quot;\n\nALPHABET = \&quot;ACGT\&quot;\nSOURCE_SHEET = \&quot;Binding_data\&quot;\n\n# Reference kernels (DNA alphabet) used by the design. Insertions can make the\n# actual kernel longer; these are the unperturbed consensus registers.\nREFERENCE_KERNELS = {\n    \&quot;P2\&quot;: \&quot;TGTATATA\&quot;,\n    \&quot;P4\&quot;: \&quot;TGTATATTA\&quot;,\n    \&quot;P5\&quot;: \&quot;TGTATTATTA\&quot;,\n}\n\nSUBLIBRARY_DESCRIPTIONS = {\n    \&quot;Ia\&quot;: \&quot;Single mutants of the consensus motifs.\&quot;,\n    \&quot;Ib\&quot;: \&quot;Double mutants of the consensus motifs.\&quot;,\n    \&quot;Ic\&quot;: \&quot;Randomized residues downstream of the UGUA core (PUM2 positions 5-8).\&quot;,\n    \&quot;Id_i\&quot;: \&quot;Variants of upstream positions -3 to -1.\&quot;,\n    \&quot;Id_ii\&quot;: \&quot;Variants of flanks -2, -1, +1, +2 around the consensus and UGUA-core variants.\&quot;,\n    \&quot;Id_iii\&quot;: \&quot;Variants of flanks -3, -2, -1, +1, +2 around the consensus and UGUA-core variants.\&quot;,\n    \&quot;Ie\&quot;: \&quot;Insertions of 1-6 nt into the motif.\&quot;,\n    \&quot;If\&quot;: \&quot;Consensus sequences and UGUA-core variants (UAUA, ACAC).\&quot;,\n}\n\nMUTATION_RE = re.compile(r\&quot;\\[([^\\]]+)\\]\&quot;)\nSUBSTITUTION_RE = re.compile(r\&quot;^([ACGT])([+-]?\\d+)([ACGT])$\&quot;)\nINSERTION_RE = re.compile(r\&quot;^\\+([+-]?\\d+)([ACGT]+)$\&quot;)\n\n# Raw column -&gt; tidy column. Only populated, meaningful columns are kept.\nRAW_TO_CLEAN = {\n    \&quot;Unnamed: 0\&quot;: \&quot;construct_id\&quot;,\n    \&quot;Name\&quot;: \&quot;construct_name\&quot;,\n    \&quot;Library\&quot;: \&quot;sublibrary\&quot;,\n    \&quot;Scaffold\&quot;: \&quot;scaffold\&quot;,\n    \&quot;Scaffold_5prime_Sequence\&quot;: \&quot;scaffold_5p\&quot;,\n    \&quot;Scaffold_3prime_Sequence\&quot;: \&quot;scaffold_3p\&quot;,\n    \&quot;Sequence\&quot;: \&quot;rna_sequence\&quot;,\n    \&quot;Accessible_sequence*\&quot;: \&quot;accessible_sequence\&quot;,\n    \&quot;PUF_ENTIRE\&quot;: \&quot;puf_entire\&quot;,\n    \&quot;PUF_KERNEL\&quot;: \&quot;puf_kernel\&quot;,\n    \&quot;PUF_CAP\&quot;: \&quot;puf_cap\&quot;,\n    \&quot;PUF_HEAD\&quot;: \&quot;puf_head\&quot;,\n    \&quot;PUF_ABDOMEN\&quot;: \&quot;puf_abdomen\&quot;,\n    \&quot;PUF_FEET\&quot;: \&quot;puf_feet\&quot;,\n    \&quot;PUF_TAIL\&quot;: \&quot;puf_tail\&quot;,\n    \&quot;PUF_KERNEL_SEQ\&quot;: \&quot;kernel_seq\&quot;,\n    \&quot;PUF_CAP_SEQ\&quot;: \&quot;cap_seq\&quot;,\n    \&quot;PUF_HEAD_SEQ\&quot;: \&quot;head_seq\&quot;,\n    \&quot;PUF_ABDOMEN_SEQ\&quot;: \&quot;abdomen_seq\&quot;,\n    \&quot;PUF_FEET_SEQ\&quot;: \&quot;feet_seq\&quot;,\n    \&quot;PUF_TAIL_SEQ\&quot;: \&quot;tail_seq\&quot;,\n    \&quot;PUF_MUTATIONS\&quot;: \&quot;n_puf_mutations\&quot;,\n    \&quot;PUF_INSERTIONS\&quot;: \&quot;n_puf_insertions\&quot;,\n    \&quot;dG_fold_25C [kcal/mol]\&quot;: \&quot;dg_fold_25c\&quot;,\n    \&quot;dG_fold_37C [kcal/mol]\&quot;: \&quot;dg_fold_37c\&quot;,\n    \&quot;PUM2_dG_25C_mean [kcal/mol]\&quot;: \&quot;pum2_dg_25c\&quot;,\n    \&quot;PUM2_dG_25C_error [kcal/mol]\&quot;: \&quot;pum2_dg_25c_err\&quot;,\n    \&quot;PUM2_ddG_25C [kcal/mol]\&quot;: \&quot;pum2_ddg_25c\&quot;,\n    \&quot;PUM2_number_clusters_25C_replicate1\&quot;: \&quot;pum2_n_clusters_25c_r1\&quot;,\n    \&quot;PUM2_number_clusters_25C_replicate2\&quot;: \&quot;pum2_n_clusters_25c_r2\&quot;,\n    \&quot;PUM2_dG_37C [kcal/mol]\&quot;: \&quot;pum2_dg_37c\&quot;,\n    \&quot;PUM2_dG_37C_error [kcal/mol]\&quot;: \&quot;pum2_dg_37c_err\&quot;,\n    \&quot;PUM2_ddG_37C [kcal/mol]\&quot;: \&quot;pum2_ddg_37c\&quot;,\n    \&quot;PUM2_number_clusters_37C\&quot;: \&quot;pum2_n_clusters_37c\&quot;,\n    \&quot;PUM1_dG [kcal/mol]\&quot;: \&quot;pum1_dg\&quot;,\n    \&quot;PUM1_dG_error [kcal/mol]\&quot;: \&quot;pum1_dg_err\&quot;,\n    \&quot;PUM1_ddG [kcal/mol]\&quot;: \&quot;pum1_ddg\&quot;,\n    \&quot;PUM1_number_clusters\&quot;: \&quot;pum1_n_clusters\&quot;,\n    \&quot;mutPUM1_dG [kcal/mol]\&quot;: \&quot;mutpum1_dg\&quot;,\n    \&quot;mutPUM1_dG_error [kcal/mol]\&quot;: \&quot;mutpum1_dg_err\&quot;,\n    \&quot;mutPUM1_ddG [kcal/mol]\&quot;: \&quot;mutpum1_ddg\&quot;,\n    \&quot;mutPUM1_number_clusters\&quot;: \&quot;mutpum1_n_clusters\&quot;,\n    \&quot;ddG_pred [kcal/mol]\&quot;: \&quot;ddg_pred\&quot;,\n    \&quot;ddG_pred_6U [kcal/mol]\&quot;: \&quot;ddg_pred_6u\&quot;,\n}\n\nCOLUMN_DESCRIPTIONS = {\n    \&quot;construct_id\&quot;: \&quot;Original row number in Binding_data (0..5205); stable identifier.\&quot;,\n    \&quot;construct_name\&quot;: \&quot;Full design name (sublibrary_scaffold_modules_[mutations]).\&quot;,\n    \&quot;design_detail\&quot;: \&quot;Detailed design group parsed from construct_name (Ia..If, Id_i..Id_iii).\&quot;,\n    \&quot;sublibrary\&quot;: \&quot;Source Library column: Ia, Ib, Ic, Id, Ie, If.\&quot;,\n    \&quot;scaffold\&quot;: \&quot;RNA scaffold ID: S1a, S1b, S2a, S2b.\&quot;,\n    \&quot;scaffold_5p\&quot;: \&quot;Constant 5&#x27; scaffold sequence flanking the designed motif.\&quot;,\n    \&quot;scaffold_3p\&quot;: \&quot;Constant 3&#x27; scaffold sequence flanking the designed motif.\&quot;,\n    \&quot;rna_sequence\&quot;: \&quot;Full RNA/DNA construct including scaffold stem.\&quot;,\n    \&quot;accessible_sequence\&quot;: \&quot;Sequence used in the global fit; excludes the S2 stem region.\&quot;,\n    \&quot;motif_family\&quot;: \&quot;Designed motif family: P2 (PUM2), P4 (Puf4) or P5 (Puf5).\&quot;,\n    \&quot;motif_reference_kernel\&quot;: \&quot;Unperturbed consensus kernel for the motif family.\&quot;,\n    \&quot;puf_entire\&quot;: \&quot;Module code for the entire designed motif (e.g. P2E.1).\&quot;,\n    \&quot;puf_kernel\&quot;: \&quot;Module code for the kernel (head+abdomen+feet) part.\&quot;,\n    \&quot;puf_cap\&quot;: \&quot;Module code for the 5&#x27; cap.\&quot;,\n    \&quot;puf_head\&quot;: \&quot;Module code for the head block of the kernel.\&quot;,\n    \&quot;puf_abdomen\&quot;: \&quot;Module code for the abdomen block of the kernel.\&quot;,\n    \&quot;puf_feet\&quot;: \&quot;Module code for the feet block of the kernel.\&quot;,\n    \&quot;puf_tail\&quot;: \&quot;Module code for the 3&#x27; tail.\&quot;,\n    \&quot;cap_seq\&quot;: \&quot;Actual 5&#x27; cap sequence (empty string if the cap is absent).\&quot;,\n    \&quot;kernel_seq\&quot;: \&quot;Actual bound-register sequence (head+abdomen+feet).\&quot;,\n    \&quot;head_seq\&quot;: \&quot;Actual head sequence.\&quot;,\n    \&quot;abdomen_seq\&quot;: \&quot;Actual abdomen sequence.\&quot;,\n    \&quot;feet_seq\&quot;: \&quot;Actual feet sequence.\&quot;,\n    \&quot;tail_seq\&quot;: \&quot;Actual 3&#x27; tail sequence (empty string if the tail is absent).\&quot;,\n    \&quot;motif_seq\&quot;: \&quot;cap_seq + kernel_seq + tail_seq (designed motif without scaffold).\&quot;,\n    \&quot;kernel_length\&quot;: \&quot;Length of kernel_seq in nt.\&quot;,\n    \&quot;site_start_in_accessible\&quot;: \&quot;0-based start of kernel_seq inside accessible_sequence.\&quot;,\n    \&quot;upstream_flank\&quot;: \&quot;Accessible sequence 5&#x27; of the kernel.\&quot;,\n    \&quot;downstream_flank\&quot;: \&quot;Accessible sequence 3&#x27; of the kernel.\&quot;,\n    \&quot;flank_up3\&quot;: \&quot;Base at position -3 relative to the kernel (NaN if unavailable).\&quot;,\n    \&quot;flank_up2\&quot;: \&quot;Base at position -2 relative to the kernel.\&quot;,\n    \&quot;flank_up1\&quot;: \&quot;Base at position -1 relative to the kernel.\&quot;,\n    \&quot;flank_down1\&quot;: \&quot;Base at position +1 relative to the kernel.\&quot;,\n    \&quot;flank_down2\&quot;: \&quot;Base at position +2 relative to the kernel.\&quot;,\n    \&quot;n_puf_mutations\&quot;: \&quot;Source-provided count of designed mutations relative to the module reference.\&quot;,\n    \&quot;n_puf_insertions\&quot;: \&quot;Source-provided insertion count (0/1).\&quot;,\n    \&quot;mutation_tokens\&quot;: \&quot;Bracketed mutation tokens from construct_name, joined with &#x27;;&#x27;.\&quot;,\n    \&quot;n_substitutions\&quot;: \&quot;Number of substitution tokens decoded from construct_name.\&quot;,\n    \&quot;n_insertions_decoded\&quot;: \&quot;Number of insertion tokens decoded from construct_name.\&quot;,\n    \&quot;n_unknown_tokens\&quot;: \&quot;Number of mutation tokens that did not match a known pattern.\&quot;,\n    \&quot;n_mismatches_vs_reference\&quot;: \&quot;Hamming distance between kernel_seq and motif_reference_kernel (NaN if lengths differ).\&quot;,\n    \&quot;dg_fold_25c\&quot;: \&quot;Predicted RNA folding free energy at 25 C, kcal/mol.\&quot;,\n    \&quot;dg_fold_37c\&quot;: \&quot;Predicted RNA folding free energy at 37 C, kcal/mol.\&quot;,\n    \&quot;pum2_dg_25c\&quot;: \&quot;PUM2 binding free energy at 25 C, kcal/mol.\&quot;,\n    \&quot;pum2_dg_25c_err\&quot;: \&quot;Standard error of PUM2 dG at 25 C, kcal/mol.\&quot;,\n    \&quot;pum2_ddg_25c\&quot;: \&quot;PUM2 relative binding free energy at 25 C: pum2_dg_25c + 13.45, kcal/mol.\&quot;,\n    \&quot;pum2_n_clusters_25c_r1\&quot;: \&quot;Number of clusters in PUM2 25 C replicate 1.\&quot;,\n    \&quot;pum2_n_clusters_25c_r2\&quot;: \&quot;Number of clusters in PUM2 25 C replicate 2.\&quot;,\n    \&quot;pum2_dg_37c\&quot;: \&quot;PUM2 binding free energy at 37 C, kcal/mol.\&quot;,\n    \&quot;pum2_dg_37c_err\&quot;: \&quot;Standard error of PUM2 dG at 37 C, kcal/mol.\&quot;,\n    \&quot;pum2_ddg_37c\&quot;: \&quot;PUM2 relative binding free energy at 37 C, kcal/mol.\&quot;,\n    \&quot;pum2_n_clusters_37c\&quot;: \&quot;Number of clusters in PUM2 37 C measurement.\&quot;,\n    \&quot;pum1_dg\&quot;: \&quot;PUM1 binding free energy, kcal/mol.\&quot;,\n    \&quot;pum1_dg_err\&quot;: \&quot;Standard error of PUM1 dG, kcal/mol.\&quot;,\n    \&quot;pum1_ddg\&quot;: \&quot;PUM1 relative binding free energy, kcal/mol.\&quot;,\n    \&quot;pum1_n_clusters\&quot;: \&quot;Number of clusters in PUM1 measurement.\&quot;,\n    \&quot;mutpum1_dg\&quot;: \&quot;mutPUM1 binding free energy, kcal/mol.\&quot;,\n    \&quot;mutpum1_dg_err\&quot;: \&quot;Standard error of mutPUM1 dG, kcal/mol.\&quot;,\n    \&quot;mutpum1_ddg\&quot;: \&quot;mutPUM1 relative binding free energy, kcal/mol.\&quot;,\n    \&quot;mutpum1_n_clusters\&quot;: \&quot;Number of clusters in mutPUM1 measurement.\&quot;,\n    \&quot;ddg_pred\&quot;: \&quot;Article thermodynamic model prediction for PUM2 at 25 C, kcal/mol (do not use as a feature).\&quot;,\n    \&quot;ddg_pred_6u\&quot;: \&quot;Alternative article model prediction; agrees best with mutPUM1 (do not use as a feature).\&quot;,\n    \&quot;has_pum2_25c\&quot;: \&quot;True if PUM2 25 C dG is present.\&quot;,\n    \&quot;has_pum2_37c\&quot;: \&quot;True if PUM2 37 C dG is present.\&quot;,\n    \&quot;has_pum1\&quot;: \&quot;True if PUM1 dG is present.\&quot;,\n    \&quot;has_mutpum1\&quot;: \&quot;True if mutPUM1 dG is present.\&quot;,\n    \&quot;is_p2_register\&quot;: \&quot;True for P2-family constructs with an 8-nt kernel (clean PUM2 register).\&quot;,\n}\n\nfor _i in range(1, 16):\n    COLUMN_DESCRIPTIONS[f\&quot;site_p{_i}\&quot;] = (\n        f\&quot;Kernel nucleotide at position {_i} (NaN if kernel is shorter).\&quot;\n    )\n\n\ndef _design_detail(name: str) -&gt; str:\n    \&quot;\&quot;\&quot;Return the detailed design label, recovering Id_i/Id_ii/Id_iii.\&quot;\&quot;\&quot;\n    parts = name.split(\&quot;_\&quot;)\n    if parts and parts[0] == \&quot;Id\&quot; and len(parts) &gt; 1:\n        return f\&quot;Id_{parts[1]}\&quot;\n    return parts[0] if parts else \&quot;\&quot;\n\n\ndef _decode_mutations(name: str) -&gt; dict[str, object]:\n    \&quot;\&quot;\&quot;Decode bracketed tokens such as [T7C], [C-2T], [+4CT], [+-1CCCT].\&quot;\&quot;\&quot;\n    tokens = MUTATION_RE.findall(name)\n    substitutions: list[str] = []\n    insertions: list[str] = []\n    unknown: list[str] = []\n    for token in tokens:\n        if INSERTION_RE.match(token):\n            insertions.append(token)\n        elif SUBSTITUTION_RE.match(token):\n            substitutions.append(token)\n        else:\n            unknown.append(token)\n    return {\n        \&quot;mutation_tokens\&quot;: \&quot;;\&quot;.join(tokens),\n        \&quot;n_substitutions\&quot;: len(substitutions),\n        \&quot;n_insertions_decoded\&quot;: len(insertions),\n        \&quot;n_unknown_tokens\&quot;: len(unknown),\n    }\n\n\ndef _hamming(a: str | float, b: str | float) -&gt; float:\n    \&quot;\&quot;\&quot;Hamming distance for equal-length strings, otherwise NaN.\&quot;\&quot;\&quot;\n    if not isinstance(a, str) or not isinstance(b, str) or len(a) != len(b):\n        return np.nan\n    return float(sum(x != y for x, y in zip(a, b)))\n\n\ndef _extract_flanks(accessible: str, kernel: str) -&gt; dict[str, object]:\n    \&quot;\&quot;\&quot;Locate the kernel and extract -3..-1 / +1..+2 flanking bases.\&quot;\&quot;\&quot;\n    start = accessible.find(kernel)\n    if start &lt; 0:\n        return {\n            \&quot;site_start_in_accessible\&quot;: np.nan,\n            \&quot;upstream_flank\&quot;: np.nan,\n            \&quot;downstream_flank\&quot;: np.nan,\n            \&quot;flank_up3\&quot;: np.nan,\n            \&quot;flank_up2\&quot;: np.nan,\n            \&quot;flank_up1\&quot;: np.nan,\n            \&quot;flank_down1\&quot;: np.nan,\n            \&quot;flank_down2\&quot;: np.nan,\n        }\n    upstream = accessible[:start]\n    downstream = accessible[start + len(kernel):]\n\n    def take(seq: str, index: int) -&gt; object:\n        return seq[index] if len(seq) &gt;= abs(index) and index != 0 else np.nan\n\n    return {\n        \&quot;site_start_in_accessible\&quot;: start,\n        \&quot;upstream_flank\&quot;: upstream,\n        \&quot;downstream_flank\&quot;: downstream,\n        \&quot;flank_up3\&quot;: upstream[-3] if len(upstream) &gt;= 3 else np.nan,\n        \&quot;flank_up2\&quot;: upstream[-2] if len(upstream) &gt;= 2 else np.nan,\n        \&quot;flank_up1\&quot;: upstream[-1] if len(upstream) &gt;= 1 else np.nan,\n        \&quot;flank_down1\&quot;: downstream[0] if len(downstream) &gt;= 1 else np.nan,\n        \&quot;flank_down2\&quot;: downstream[1] if len(downstream) &gt;= 2 else np.nan,\n    }\n\n\ndef load_raw(path: Path) -&gt; pd.DataFrame:\n    \&quot;\&quot;\&quot;Load the Binding_data sheet and keep only meaningful columns.\&quot;\&quot;\&quot;\n    raw = pd.read_excel(path, sheet_name=SOURCE_SHEET)\n    missing = sorted(set(RAW_TO_CLEAN) - set(raw.columns))\n    if missing:\n        raise KeyError(f\&quot;Missing expected columns in {path.name}: {missing}\&quot;)\n    return raw[list(RAW_TO_CLEAN)].rename(columns=RAW_TO_CLEAN).copy()\n\n\ndef recode(raw: pd.DataFrame) -&gt; pd.DataFrame:\n    \&quot;\&quot;\&quot;Build the tidy, one-row-per-construct table.\&quot;\&quot;\&quot;\n    df = raw.copy()\n    df[\&quot;construct_id\&quot;] = df[\&quot;construct_id\&quot;].astype(int)\n    df[\&quot;design_detail\&quot;] = df[\&quot;construct_name\&quot;].map(_design_detail)\n\n    for col in (\&quot;cap_seq\&quot;, \&quot;tail_seq\&quot;):\n        df[col] = df[col].fillna(\&quot;\&quot;).astype(str)\n    for col in (\&quot;kernel_seq\&quot;, \&quot;head_seq\&quot;, \&quot;abdomen_seq\&quot;, \&quot;feet_seq\&quot;):\n        df[col] = df[col].astype(str)\n\n    df[\&quot;motif_family\&quot;] = df[\&quot;puf_entire\&quot;].str.extract(r\&quot;^(P\\d)\&quot;, expand=False)\n    df[\&quot;motif_reference_kernel\&quot;] = df[\&quot;motif_family\&quot;].map(REFERENCE_KERNELS)\n    df[\&quot;motif_seq\&quot;] = df[\&quot;cap_seq\&quot;] + df[\&quot;kernel_seq\&quot;] + df[\&quot;tail_seq\&quot;]\n    df[\&quot;kernel_length\&quot;] = df[\&quot;kernel_seq\&quot;].str.len().astype(int)\n\n    mutation_cols = df[\&quot;construct_name\&quot;].map(_decode_mutations).apply(pd.Series)\n    df = pd.concat([df, mutation_cols], axis=1)\n    df[\&quot;n_mismatches_vs_reference\&quot;] = [\n        _hamming(k, ref)\n        for k, ref in zip(df[\&quot;kernel_seq\&quot;], df[\&quot;motif_reference_kernel\&quot;])\n    ]\n\n    flank_cols = [\n        _extract_flanks(acc, ker)\n        for acc, ker in zip(df[\&quot;accessible_sequence\&quot;], df[\&quot;kernel_seq\&quot;])\n    ]\n    df = pd.concat([df, pd.DataFrame(flank_cols, index=df.index)], axis=1)\n\n    for i in range(1, 16):\n        df[f\&quot;site_p{i}\&quot;] = df[\&quot;kernel_seq\&quot;].str[i - 1]\n\n    for target, flag in [\n        (\&quot;pum2_dg_25c\&quot;, \&quot;has_pum2_25c\&quot;),\n        (\&quot;pum2_dg_37c\&quot;, \&quot;has_pum2_37c\&quot;),\n        (\&quot;pum1_dg\&quot;, \&quot;has_pum1\&quot;),\n        (\&quot;mutpum1_dg\&quot;, \&quot;has_mutpum1\&quot;),\n    ]:\n        df[flag] = df[target].notna()\n\n    df[\&quot;is_p2_register\&quot;] = (df[\&quot;motif_family\&quot;] == \&quot;P2\&quot;) &amp; (df[\&quot;kernel_length\&quot;] == 8)\n\n    ordered = [c for c in RAW_TO_CLEAN.values() if c in df.columns]\n    ordered += [\n        \&quot;design_detail\&quot;,\n        \&quot;motif_family\&quot;,\n        \&quot;motif_reference_kernel\&quot;,\n        \&quot;motif_seq\&quot;,\n        \&quot;kernel_length\&quot;,\n        \&quot;site_start_in_accessible\&quot;,\n        \&quot;upstream_flank\&quot;,\n        \&quot;downstream_flank\&quot;,\n        \&quot;flank_up3\&quot;,\n        \&quot;flank_up2\&quot;,\n        \&quot;flank_up1\&quot;,\n        \&quot;flank_down1\&quot;,\n        \&quot;flank_down2\&quot;,\n    ]\n    ordered += [f\&quot;site_p{i}\&quot; for i in range(1, 16)]\n    ordered += [\n        \&quot;mutation_tokens\&quot;,\n        \&quot;n_substitutions\&quot;,\n        \&quot;n_insertions_decoded\&quot;,\n        \&quot;n_unknown_tokens\&quot;,\n        \&quot;n_mismatches_vs_reference\&quot;,\n        \&quot;has_pum2_25c\&quot;,\n        \&quot;has_pum2_37c\&quot;,\n        \&quot;has_pum1\&quot;,\n        \&quot;has_mutpum1\&quot;,\n        \&quot;is_p2_register\&quot;,\n    ]\n    ordered = list(dict.fromkeys(ordered))\n    return df[ordered]\n\n\ndef build_p2_model(tidy: pd.DataFrame) -&gt; tuple[pd.DataFrame, dict[str, object]]:\n    \&quot;\&quot;\&quot;Build an effect-coded design matrix for the 8-nt PUM2 register.\&quot;\&quot;\&quot;\n    p2 = tidy[tidy[\&quot;is_p2_register\&quot;]].copy()\n    reference = REFERENCE_KERNELS[\&quot;P2\&quot;]\n\n    core_features: list[str] = []\n    for position, ref_base in enumerate(reference, start=1):\n        for base in ALPHABET:\n            if base == ref_base:\n                continue\n            column = f\&quot;core_p{position}_{base}\&quot;\n            p2[column] = (p2[f\&quot;site_p{position}\&quot;] == base).astype(\&quot;int8\&quot;)\n            core_features.append(column)\n\n    flank_features: list[str] = []\n    for flank in (\&quot;up3\&quot;, \&quot;up2\&quot;, \&quot;up1\&quot;, \&quot;down1\&quot;, \&quot;down2\&quot;):\n        for base in ALPHABET:\n            column = f\&quot;flank_{flank}_{base}\&quot;\n            p2[column] = (p2[f\&quot;flank_{flank}\&quot;] == base).astype(\&quot;int8\&quot;)\n            flank_features.append(column)\n\n    id_columns = [\n        \&quot;construct_id\&quot;,\n        \&quot;construct_name\&quot;,\n        \&quot;design_detail\&quot;,\n        \&quot;sublibrary\&quot;,\n        \&quot;scaffold\&quot;,\n        \&quot;kernel_seq\&quot;,\n        \&quot;upstream_flank\&quot;,\n        \&quot;downstream_flank\&quot;,\n        \&quot;flank_up3\&quot;,\n        \&quot;flank_up2\&quot;,\n        \&quot;flank_up1\&quot;,\n        \&quot;flank_down1\&quot;,\n        \&quot;flank_down2\&quot;,\n    ]\n    target_columns = [\n        \&quot;pum2_ddg_25c\&quot;,\n        \&quot;pum2_ddg_37c\&quot;,\n        \&quot;pum2_dg_25c_err\&quot;,\n        \&quot;pum2_n_clusters_25c_r1\&quot;,\n        \&quot;pum2_n_clusters_25c_r2\&quot;,\n        \&quot;ddg_pred\&quot;,\n        \&quot;ddg_pred_6u\&quot;,\n    ]\n    model = p2[id_columns + core_features + flank_features + target_columns].copy()\n    metadata = {\n        \&quot;subset\&quot;: \&quot;P2 family, 8-nt kernel (is_p2_register == True)\&quot;,\n        \&quot;n_rows\&quot;: int(len(model)),\n        \&quot;reference_kernel\&quot;: reference,\n        \&quot;target\&quot;: \&quot;pum2_ddg_25c\&quot;,\n        \&quot;secondary_target\&quot;: \&quot;pum2_ddg_37c\&quot;,\n        \&quot;core_features\&quot;: core_features,\n        \&quot;flank_features\&quot;: flank_features,\n        \&quot;encoding\&quot;: (\n            \&quot;Core: effect coding vs the P2 consensus (TGTATATA); one indicator per \&quot;\n            \&quot;non-reference base, reference base gives all zeros. Flanks: full \&quot;\n            \&quot;one-hot for positions -3..-1 and +1..+2.\&quot;\n        ),\n        \&quot;usage_note\&quot;: (\n            \&quot;Fit pum2_ddg_25c ~ intercept + core_features + optional flank features. \&quot;\n            \&quot;Do not use ddg_pred or ddg_pred_6u as features; they are external \&quot;\n            \&quot;predictions from the article.\&quot;\n        ),\n    }\n    return model, metadata\n\n\ndef build_library_summary(tidy: pd.DataFrame) -&gt; pd.DataFrame:\n    \&quot;\&quot;\&quot;Counts and missingness by detailed design group.\&quot;\&quot;\&quot;\n    summary = (\n        tidy.groupby(\&quot;design_detail\&quot;, dropna=False)\n        .agg(\n            n=(\&quot;construct_id\&quot;, \&quot;size\&quot;),\n            n_p2_register=(\&quot;is_p2_register\&quot;, \&quot;sum\&quot;),\n            has_pum2_25c=(\&quot;has_pum2_25c\&quot;, \&quot;mean\&quot;),\n            has_pum2_37c=(\&quot;has_pum2_37c\&quot;, \&quot;mean\&quot;),\n            has_pum1=(\&quot;has_pum1\&quot;, \&quot;mean\&quot;),\n            has_mutpum1=(\&quot;has_mutpum1\&quot;, \&quot;mean\&quot;),\n        )\n        .reset_index()\n        .sort_values(\&quot;design_detail\&quot;)\n    )\n    summary[\&quot;description\&quot;] = summary[\&quot;design_detail\&quot;].map(SUBLIBRARY_DESCRIPTIONS)\n    return summary\n\n\ndef build_column_dictionary(tidy: pd.DataFrame) -&gt; pd.DataFrame:\n    \&quot;\&quot;\&quot;Machine-readable column descriptions plus dtype and missingness.\&quot;\&quot;\&quot;\n    rows = []\n    for column in tidy.columns:\n        rows.append(\n            {\n                \&quot;column\&quot;: column,\n                \&quot;description\&quot;: COLUMN_DESCRIPTIONS.get(column, \&quot;\&quot;),\n                \&quot;dtype\&quot;: str(tidy[column].dtype),\n                \&quot;n_missing\&quot;: int(tidy[column].isna().sum()),\n            }\n        )\n    return pd.DataFrame(rows)\n\n\ndef validate(tidy: pd.DataFrame) -&gt; dict[str, object]:\n    \&quot;\&quot;\&quot;Check the invariants that the recoding relies on.\&quot;\&quot;\&quot;\n    checks: dict[str, object] = {}\n    checks[\&quot;n_rows\&quot;] = int(len(tidy))\n    checks[\&quot;unique_construct_ids\&quot;] = bool(tidy[\&quot;construct_id\&quot;].is_unique)\n    checks[\&quot;kernel_in_accessible\&quot;] = bool(\n        (tidy[\&quot;kernel_seq\&quot;] == \&quot;\&quot;).sum() == 0\n        and tidy.apply(\n            lambda r: r[\&quot;kernel_seq\&quot;] in r[\&quot;accessible_sequence\&quot;], axis=1\n        ).all()\n    )\n    checks[\&quot;motif_in_accessible\&quot;] = bool(\n        tidy.apply(lambda r: r[\&quot;motif_seq\&quot;] in r[\&quot;accessible_sequence\&quot;], axis=1).all()\n    )\n    checks[\&quot;kernel_equals_head_abdomen_feet\&quot;] = bool(\n        (tidy[\&quot;kernel_seq\&quot;] == tidy[\&quot;head_seq\&quot;] + tidy[\&quot;abdomen_seq\&quot;] + tidy[\&quot;feet_seq\&quot;]).all()\n    )\n    offset = tidy[\&quot;pum2_dg_25c\&quot;] - tidy[\&quot;pum2_ddg_25c\&quot;]\n    checks[\&quot;ddg_offset_25c\&quot;] = {\n        \&quot;min\&quot;: float(offset.min()),\n        \&quot;max\&quot;: float(offset.max()),\n    }\n    checks[\&quot;ddg_offset_constant\&quot;] = bool(np.isclose(offset, -13.45).all())\n    checks[\&quot;unknown_mutation_tokens\&quot;] = int(tidy[\&quot;n_unknown_tokens\&quot;].sum())\n    checks[\&quot;n_p2_register\&quot;] = int(tidy[\&quot;is_p2_register\&quot;].sum())\n    return checks\n\n\ndef write_outputs(tidy: pd.DataFrame, out_dir: Path) -&gt; None:\n    \&quot;\&quot;\&quot;Write all derived tables and metadata.\&quot;\&quot;\&quot;\n    out_dir.mkdir(parents=True, exist_ok=True)\n    model, metadata = build_p2_model(tidy)\n\n    tidy.to_csv(out_dir / \&quot;pum2_binding.csv\&quot;, index=False)\n    model.to_csv(out_dir / \&quot;pum2_p2_model.csv\&quot;, index=False)\n    build_library_summary(tidy).to_csv(out_dir / \&quot;library_summary.csv\&quot;, index=False)\n    build_column_dictionary(tidy).to_csv(out_dir / \&quot;column_dictionary.csv\&quot;, index=False)\n    (out_dir / \&quot;model_metadata.json\&quot;).write_text(\n        json.dumps(metadata, indent=2, ensure_ascii=False) + \&quot;\\n\&quot;, encoding=\&quot;utf-8\&quot;\n    )\n\n    print(f\&quot;wrote {out_dir / &#x27;pum2_binding.csv&#x27;} ({tidy.shape[0]} x {tidy.shape[1]})\&quot;)\n    print(f\&quot;wrote {out_dir / &#x27;pum2_p2_model.csv&#x27;} ({model.shape[0]} x {model.shape[1]})\&quot;)\n\n\ndef main() -&gt; None:\n    parser = argparse.ArgumentParser(description=__doc__)\n    parser.add_argument(\&quot;--raw\&quot;, type=Path, default=DEFAULT_RAW, help=\&quot;Source .xlsx file\&quot;)\n    parser.add_argument(\&quot;--out\&quot;, type=Path, default=DEFAULT_OUT, help=\&quot;Output directory\&quot;)\n    parser.add_argument(\n        \&quot;--check\&quot;, action=\&quot;store_true\&quot;, help=\&quot;Only load and validate; do not write outputs\&quot;\n    )\n    args = parser.parse_args()\n\n    raw = load_raw(args.raw)\n    tidy = recode(raw)\n    checks = validate(tidy)\n    print(json.dumps(checks, indent=2, ensure_ascii=False))\n\n    if not args.check:\n        write_outputs(tidy, args.out)\n\n\nif __name__ == \&quot;__main__\&quot;:\n    main()\n&quot;
    },
    &quot;/workspaces/codespaces-jupyter/src/__init__.py&quot;: {
      &quot;type&quot;: &quot;add&quot;,
      &quot;content&quot;: &quot;\&quot;\&quot;\&quot;Data preparation utilities for the PUM2 RNA-binding project.\&quot;\&quot;\&quot;\n&quot;
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nA src/__init__.py\nA src/prepare_data.py\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-8b1ac17f3bed8e01&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/src/prepare_data.py&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -239,5 +239,2 @@\n \n-    def take(seq: str, index: int) -&gt; object:\n-        return seq[index] if len(seq) &gt;= abs(index) and index != 0 else np.nan\n-\n     return {\n&quot;,
      &quot;move_path&quot;: null
    },
    &quot;/workspaces/codespaces-jupyter/requirements.txt&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -2,2 +2,3 @@\n matplotlib==3.8.4\n+openpyxl==3.1.5\n pandas==2.2.2\n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM src/prepare_data.py\nM requirements.txt\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Ход работы</summary><p>Запускаю валидацию и генерацию таблиц.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -m src.prepare_data --check&#x27;</pre><pre>{
  &quot;n_rows&quot;: 5206,
  &quot;unique_construct_ids&quot;: true,
  &quot;kernel_in_accessible&quot;: true,
  &quot;motif_in_accessible&quot;: true,
  &quot;kernel_equals_head_abdomen_feet&quot;: true,
  &quot;ddg_offset_25c&quot;: {
    &quot;min&quot;: -13.450000000000001,
    &quot;max&quot;: -13.45
  },
  &quot;ddg_offset_constant&quot;: true,
  &quot;unknown_mutation_tokens&quot;: 0,
  &quot;n_p2_register&quot;: 1571
}
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -m src.prepare_data&#x27;</pre><pre>{
  &quot;n_rows&quot;: 5206,
  &quot;unique_construct_ids&quot;: true,
  &quot;kernel_in_accessible&quot;: true,
  &quot;motif_in_accessible&quot;: true,
  &quot;kernel_equals_head_abdomen_feet&quot;: true,
  &quot;ddg_offset_25c&quot;: {
    &quot;min&quot;: -13.450000000000001,
    &quot;max&quot;: -13.45
  },
  &quot;ddg_offset_constant&quot;: true,
  &quot;unknown_mutation_tokens&quot;: 0,
  &quot;n_p2_register&quot;: 1571
}
wrote /workspaces/codespaces-jupyter/data/processed/pum2_binding.csv (5206 x 82)
wrote /workspaces/codespaces-jupyter/data/processed/pum2_p2_model.csv (1571 x 64)
</pre></details>

<details><summary>Команда и вывод · код выхода 1</summary><pre>/bin/bash -c &#x27;cd data/processed &amp;&amp; ls -lh &amp;&amp; python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
print(df.shape)
print(list(df.columns))
print(df[[&#x27;&quot;&#x27;&quot;&#x27;construct_id&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;design_detail&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;motif_family&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;flank_up1&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;flank_down1&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_25c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;is_p2_register&#x27;&quot;&#x27;&quot;&#x27;]].head(5).to_string())
print(&#x27;&quot;&#x27;&quot;&#x27;\nmodel:&#x27;&quot;&#x27;&quot;&#x27;)
m=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;pum2_p2_model.csv&#x27;&quot;&#x27;&quot;&#x27;)
print(m.shape)
print([c for c in m.columns if c.startswith(&#x27;&quot;&#x27;&quot;&#x27;core_&#x27;&quot;&#x27;&quot;&#x27;)][:10], &#x27;&quot;&#x27;&quot;&#x27;...&#x27;&quot;&#x27;&quot;&#x27;)
print(m[[&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p1_C&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p1_G&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p1_T&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p8_T&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]].head(5).to_string())
print(&#x27;&quot;&#x27;&quot;&#x27;\nsummary:&#x27;&quot;&#x27;&quot;&#x27;)
print(pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;library_summary.csv&#x27;&quot;&#x27;&quot;&#x27;).to_string())
PY&#x27;</pre><pre>total 2.8M
-rw-rw-rw- 1 codespace codespace 6.0K Dec 10 18:06 column_dictionary.csv
-rw-rw-rw- 1 codespace codespace 1.1K Dec 10 18:06 library_summary.csv
-rw-rw-rw- 1 codespace codespace 1.4K Dec 10 18:06 model_metadata.json
-rw-rw-rw- 1 codespace codespace 2.5M Dec 10 18:06 pum2_binding.csv
-rw-rw-rw- 1 codespace codespace 365K Dec 10 18:06 pum2_p2_model.csv
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 10, in &lt;module&gt;
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/core/frame.py&quot;, line 4108, in __getitem__
(5206, 82)
[&#x27;construct_id&#x27;, &#x27;construct_name&#x27;, &#x27;sublibrary&#x27;, &#x27;scaffold&#x27;, &#x27;scaffold_5p&#x27;, &#x27;scaffold_3p&#x27;, &#x27;rna_sequence&#x27;, &#x27;accessible_sequence&#x27;, &#x27;puf_entire&#x27;, &#x27;puf_kernel&#x27;, &#x27;puf_cap&#x27;, &#x27;puf_head&#x27;, &#x27;puf_abdomen&#x27;, &#x27;puf_feet&#x27;, &#x27;puf_tail&#x27;, &#x27;kernel_seq&#x27;, &#x27;cap_seq&#x27;, &#x27;head_seq&#x27;, &#x27;abdomen_seq&#x27;, &#x27;feet_seq&#x27;, &#x27;tail_seq&#x27;, &#x27;n_puf_mutations&#x27;, &#x27;n_puf_insertions&#x27;, &#x27;dg_fold_25c&#x27;, &#x27;dg_fold_37c&#x27;, &#x27;pum2_dg_25c&#x27;, &#x27;pum2_dg_25c_err&#x27;, &#x27;pum2_ddg_25c&#x27;, &#x27;pum2_n_clusters_25c_r1&#x27;, &#x27;pum2_n_clusters_25c_r2&#x27;, &#x27;pum2_dg_37c&#x27;, &#x27;pum2_dg_37c_err&#x27;, &#x27;pum2_ddg_37c&#x27;, &#x27;pum2_n_clusters_37c&#x27;, &#x27;pum1_dg&#x27;, &#x27;pum1_dg_err&#x27;, &#x27;pum1_ddg&#x27;, &#x27;pum1_n_clusters&#x27;, &#x27;mutpum1_dg&#x27;, &#x27;mutpum1_dg_err&#x27;, &#x27;mutpum1_ddg&#x27;, &#x27;mutpum1_n_clusters&#x27;, &#x27;ddg_pred&#x27;, &#x27;ddg_pred_6u&#x27;, &#x27;design_detail&#x27;, &#x27;motif_family&#x27;, &#x27;motif_reference_kernel&#x27;, &#x27;motif_seq&#x27;, &#x27;kernel_length&#x27;, &#x27;site_start_in_accessible&#x27;, &#x27;upstream_flank&#x27;, &#x27;downstream_flank&#x27;, &#x27;flank_up3&#x27;, &#x27;flank_up2&#x27;, &#x27;flank_up1&#x27;, &#x27;flank_down1&#x27;, &#x27;flank_down2&#x27;, &#x27;site_p1&#x27;, &#x27;site_p2&#x27;, &#x27;site_p3&#x27;, &#x27;site_p4&#x27;, &#x27;site_p5&#x27;, &#x27;site_p6&#x27;, &#x27;site_p7&#x27;, &#x27;site_p8&#x27;, &#x27;site_p9&#x27;, &#x27;site_p10&#x27;, &#x27;site_p11&#x27;, &#x27;site_p12&#x27;, &#x27;site_p13&#x27;, &#x27;site_p14&#x27;, &#x27;site_p15&#x27;, &#x27;mutation_tokens&#x27;, &#x27;n_substitutions&#x27;, &#x27;n_insertions_decoded&#x27;, &#x27;n_unknown_tokens&#x27;, &#x27;n_mismatches_vs_reference&#x27;, &#x27;has_pum2_25c&#x27;, &#x27;has_pum2_37c&#x27;, &#x27;has_pum1&#x27;, &#x27;has_mutpum1&#x27;, &#x27;is_p2_register&#x27;]
   construct_id design_detail motif_family kernel_seq flank_up1 flank_down1  pum2_dg_25c  pum2_ddg_25c  is_p2_register
0             0            Ia           P2   TGTATACA         T           T      -11.105         2.345            True
1             1            Ia           P2   TGTATAAA         T           T      -12.113         1.337            True
2             2            Ia           P2   TGTATATG         T           T      -12.062         1.388            True
3             3            Ia           P2   TGTATATC         T           T      -11.936         1.514            True
4             4            Ic           P2   TGTATATT         T           T      -12.545         0.905            True

model:
(1571, 64)
[&#x27;core_p1_A&#x27;, &#x27;core_p1_C&#x27;, &#x27;core_p1_G&#x27;, &#x27;core_p2_A&#x27;, &#x27;core_p2_C&#x27;, &#x27;core_p2_T&#x27;, &#x27;core_p3_A&#x27;, &#x27;core_p3_C&#x27;, &#x27;core_p3_G&#x27;, &#x27;core_p4_C&#x27;] ...
    indexer = self.columns._get_indexer_strict(key, &quot;columns&quot;)[1]
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/core/indexes/base.py&quot;, line 6200, in _get_indexer_strict
    self._raise_if_missing(keyarr, indexer, axis_name)
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/core/indexes/base.py&quot;, line 6252, in _raise_if_missing
    raise KeyError(f&quot;{not_found} not in index&quot;)
KeyError: &quot;[&#x27;core_p1_T&#x27;] not in index&quot;
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;cd data/processed &amp;&amp; python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
m=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;pum2_p2_model.csv&#x27;&quot;&#x27;&quot;&#x27;)
print(&quot;shape:&quot;, m.shape)
print(&quot;n core:&quot;, sum(c.startswith(&#x27;&quot;&#x27;&quot;&#x27;core_&#x27;&quot;&#x27;&quot;&#x27;) for c in m.columns), &quot;n flank:&quot;, sum(c.startswith(&#x27;&quot;&#x27;&quot;&#x27;flank_&#x27;&quot;&#x27;&quot;&#x27;) for c in m.columns))
print([c for c in m.columns if c.startswith(&#x27;&quot;&#x27;&quot;&#x27;core_&#x27;&quot;&#x27;&quot;&#x27;)])
print(m[[&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p1_C&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p2_A&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;core_p8_T&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]].head(4).to_string())
# sanity: consensus core rows all-zero core
ref=&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;
r=m[m.kernel_seq==ref]
print(&quot;consensus n:&quot;,len(r),&quot;core sum:&quot;, r[[c for c in m.columns if c.startswith(&#x27;&quot;&#x27;&quot;&#x27;core_&#x27;&quot;&#x27;&quot;&#x27;)]].sum(axis=1).max())
print(&#x27;&quot;&#x27;&quot;&#x27;\nsummary:\n&#x27;&quot;&#x27;&quot;&#x27;,pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;library_summary.csv&#x27;&quot;&#x27;&quot;&#x27;).to_string())
print(&#x27;&quot;&#x27;&quot;&#x27;\nmetadata:\n&#x27;&quot;&#x27;&quot;&#x27;,open(&#x27;&quot;&#x27;&quot;&#x27;model_metadata.json&#x27;&quot;&#x27;&quot;&#x27;).read())
PY&#x27;</pre><pre>shape: (1571, 64)
n core: 24 n flank: 25
[&#x27;core_p1_A&#x27;, &#x27;core_p1_C&#x27;, &#x27;core_p1_G&#x27;, &#x27;core_p2_A&#x27;, &#x27;core_p2_C&#x27;, &#x27;core_p2_T&#x27;, &#x27;core_p3_A&#x27;, &#x27;core_p3_C&#x27;, &#x27;core_p3_G&#x27;, &#x27;core_p4_C&#x27;, &#x27;core_p4_G&#x27;, &#x27;core_p4_T&#x27;, &#x27;core_p5_A&#x27;, &#x27;core_p5_C&#x27;, &#x27;core_p5_G&#x27;, &#x27;core_p6_C&#x27;, &#x27;core_p6_G&#x27;, &#x27;core_p6_T&#x27;, &#x27;core_p7_A&#x27;, &#x27;core_p7_C&#x27;, &#x27;core_p7_G&#x27;, &#x27;core_p8_C&#x27;, &#x27;core_p8_G&#x27;, &#x27;core_p8_T&#x27;]
  kernel_seq  core_p1_C  core_p2_A  core_p8_T  pum2_ddg_25c
0   TGTATACA          0          0          0         2.345
1   TGTATAAA          0          0          0         1.337
2   TGTATATG          0          0          0         1.388
3   TGTATATC          0          0          0         1.514
consensus n: 320 core sum: 0

summary:
   design_detail     n  n_p2_register  has_pum2_25c  has_pum2_37c  has_pum1  has_mutpum1                                                                         description
0            Ia    83             28           1.0      0.759036  0.951807     0.939759                                             Single mutants of the consensus motifs.
1            Ib   890            284           1.0      0.513483  0.937079     0.883146                                             Double mutants of the consensus motifs.
2            Ic  1567            260           1.0      0.706445  0.929164     0.908105               Randomized residues downstream of the UGUA core (PUM2 positions 5-8).
3          Id_i   102            102           1.0      0.794118  0.990196     0.960784                                            Variants of upstream positions -3 to -1.
4         Id_ii  1675            722           1.0      0.709254  0.955821     0.937910      Variants of flanks -2, -1, +1, +2 around the consensus and UGUA-core variants.
5        Id_iii   186             94           1.0      0.752688  0.956989     0.940860  Variants of flanks -3, -2, -1, +1, +2 around the consensus and UGUA-core variants.
6            Ie   693             75           1.0      0.806638  0.952381     0.939394                                                Insertions of 1-6 nt into the motif.
7            If    10              6           1.0      1.000000  0.900000     1.000000                            Consensus sequences and UGUA-core variants (UAUA, ACAC).

metadata:
 {
  &quot;subset&quot;: &quot;P2 family, 8-nt kernel (is_p2_register == True)&quot;,
  &quot;n_rows&quot;: 1571,
  &quot;reference_kernel&quot;: &quot;TGTATATA&quot;,
  &quot;target&quot;: &quot;pum2_ddg_25c&quot;,
  &quot;secondary_target&quot;: &quot;pum2_ddg_37c&quot;,
  &quot;core_features&quot;: [
    &quot;core_p1_A&quot;,
    &quot;core_p1_C&quot;,
    &quot;core_p1_G&quot;,
    &quot;core_p2_A&quot;,
    &quot;core_p2_C&quot;,
    &quot;core_p2_T&quot;,
    &quot;core_p3_A&quot;,
    &quot;core_p3_C&quot;,
    &quot;core_p3_G&quot;,
    &quot;core_p4_C&quot;,
    &quot;core_p4_G&quot;,
    &quot;core_p4_T&quot;,
    &quot;core_p5_A&quot;,
    &quot;core_p5_C&quot;,
    &quot;core_p5_G&quot;,
    &quot;core_p6_C&quot;,
    &quot;core_p6_G&quot;,
    &quot;core_p6_T&quot;,
    &quot;core_p7_A&quot;,
    &quot;core_p7_C&quot;,
    &quot;core_p7_G&quot;,
    &quot;core_p8_C&quot;,
    &quot;core_p8_G&quot;,
    &quot;core_p8_T&quot;
  ],
  &quot;flank_features&quot;: [
    &quot;flank_up3_A&quot;,
    &quot;flank_up3_C&quot;,
    &quot;flank_up3_G&quot;,
    &quot;flank_up3_T&quot;,
    &quot;flank_up2_A&quot;,
    &quot;flank_up2_C&quot;,
    &quot;flank_up2_G&quot;,
    &quot;flank_up2_T&quot;,
    &quot;flank_up1_A&quot;,
    &quot;flank_up1_C&quot;,
    &quot;flank_up1_G&quot;,
    &quot;flank_up1_T&quot;,
    &quot;flank_down1_A&quot;,
    &quot;flank_down1_C&quot;,
    &quot;flank_down1_G&quot;,
    &quot;flank_down1_T&quot;,
    &quot;flank_down2_A&quot;,
    &quot;flank_down2_C&quot;,
    &quot;flank_down2_G&quot;,
    &quot;flank_down2_T&quot;
  ],
  &quot;encoding&quot;: &quot;Core: effect coding vs the P2 consensus (TGTATATA); one indicator per non-reference base, reference base gives all zeros. Flanks: full one-hot for positions -3..-1 and +1..+2.&quot;,
  &quot;usage_note&quot;: &quot;Fit pum2_ddg_25c ~ intercept + core_features + optional flank features. Do not use ddg_pred or ddg_pred_6u as features; they are external predictions from the article.&quot;
}

</pre></details>

<details><summary>Ход работы</summary><p>Таблицы собраны. Сниму быстрый срез позиционных эффектов для документации.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
p2=df[df.is_p2_register]
print(&quot;P2&quot;,len(p2))
ref=&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;
print(&quot;pos base n mean_ddg median_ddg&quot;)
for i in range(1,9):
    for b in &#x27;&quot;&#x27;&quot;&#x27;ACGT&#x27;&quot;&#x27;&quot;&#x27;:
        s=p2[p2[f&#x27;&quot;&#x27;&quot;&#x27;site_p{i}&#x27;&quot;&#x27;&quot;&#x27;]==b][&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]
        if len(s):
            print(f&quot;{i} {b} {len(s):4d} {s.mean():6.3f} {s.median():6.3f}&quot;)
# top high-affinity kernels
print(&quot;\nTop 10 kernels by mean ddG (n&gt;=3):&quot;)
g=p2.groupby(&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;)[&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;].agg([&#x27;&quot;&#x27;&quot;&#x27;mean&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;median&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;size&#x27;&quot;&#x27;&quot;&#x27;])
print(g[g[&#x27;&quot;&#x27;&quot;&#x27;size&#x27;&quot;&#x27;&quot;&#x27;]&gt;=3].sort_values(&#x27;&quot;&#x27;&quot;&#x27;mean&#x27;&quot;&#x27;&quot;&#x27;).head(10).to_string())
PY&#x27;</pre><pre>P2 1571
pos base n mean_ddg median_ddg
1 A  277  3.736  3.890
1 C   37  3.594  3.643
1 G   15  3.414  3.346
1 T 1242  1.857  1.883
2 A  441  1.956  1.899
2 C  297  3.714  3.872
2 G  791  1.785  1.758
2 T   42  3.532  3.497
3 A  260  3.751  3.905
3 C   38  3.959  4.152
3 G    3  4.549  4.560
3 T 1270  1.879  1.897
4 A 1217  1.870  1.892
4 C  293  3.685  3.854
4 G   27  2.247  2.076
4 T   34  3.221  3.290
5 A  115  2.183  2.266
5 C  115  2.675  2.774
5 G   44  3.562  3.738
5 T 1297  2.167  2.022
6 A 1301  2.045  1.928
6 C  103  3.278  3.239
6 G   60  3.266  3.264
6 T  107  3.095  3.003
7 A   98  2.823  2.856
7 C   91  3.335  3.327
7 G   47  3.196  3.493
7 T 1335  2.094  1.983
8 A 1295  2.069  1.956
8 C   94  3.386  3.407
8 G   48  3.532  3.776
8 T  134  2.673  2.624

Top 10 kernels by mean ddG (n&gt;=3):
                mean  median  size
kernel_seq                        
TGTAAATA    0.003444  -0.033    18
TGTACATA    0.108333   0.160     3
TGTATATA    0.206388   0.154   320
TGTATATT    0.888000   0.905     3
TGTACATT    0.964667   0.966     3
TGTACAGT    1.272000   1.351     3
TGTAATTA    1.493333   1.505     3
TGTATAGT    1.499667   1.642     3
TGTTTATA    1.627333   1.620     3
TGTAAAAA    1.666778   1.682     9
</pre></details>

<details><summary>Команда и вывод · код выхода 1</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
p2=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;).query(&#x27;&quot;&#x27;&quot;&#x27;is_p2_register&#x27;&quot;&#x27;&quot;&#x27;)
ref=&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;
rows=[]
for i in range(1,9):
    r={&#x27;&quot;&#x27;&quot;&#x27;pos&#x27;&quot;&#x27;&quot;&#x27;:i,&#x27;&quot;&#x27;&quot;&#x27;ref&#x27;&quot;&#x27;&quot;&#x27;:ref[i-1]}
    for b in &#x27;&quot;&#x27;&quot;&#x27;ACGT&#x27;&quot;&#x27;&quot;&#x27;:
        s=p2[p2[f&#x27;&quot;&#x27;&quot;&#x27;site_p{i}&#x27;&quot;&#x27;&quot;&#x27;]==b][&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]
        r[b]=f&quot;{s.mean():.2f} ({len(s)})&quot; if len(s) else &quot;—&quot;
    rows.append(r)
print(pd.DataFrame(rows).to_markdown(index=False))
# missing table
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
for c in [&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_25c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_37c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum1_dg&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutpum1_dg&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddg_pred&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddg_pred_6u&#x27;&quot;&#x27;&quot;&#x27;]:
    n=df[c].notna().sum(); print(c,n,f&quot;{n/len(df)*100:.1f}%&quot;)
PY&#x27;</pre><pre>Traceback (most recent call last):
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/compat/_optional.py&quot;, line 135, in import_optional_dependency
    module = importlib.import_module(name)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/importlib/__init__.py&quot;, line 90, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1387, in _gcd_import
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1360, in _find_and_load
  File &quot;&lt;frozen importlib._bootstrap&gt;&quot;, line 1324, in _find_and_load_unlocked
ModuleNotFoundError: No module named &#x27;tabulate&#x27;

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 11, in &lt;module&gt;
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/util/_decorators.py&quot;, line 333, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/core/frame.py&quot;, line 2983, in to_markdown
    tabulate = import_optional_dependency(&quot;tabulate&quot;)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/python/3.12.1/lib/python3.12/site-packages/pandas/compat/_optional.py&quot;, line 138, in import_optional_dependency
    raise ImportError(msg)
ImportError: Missing optional dependency &#x27;tabulate&#x27;.  Use pip or conda to install tabulate.
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
p2=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;).query(&#x27;&quot;&#x27;&quot;&#x27;is_p2_register&#x27;&quot;&#x27;&quot;&#x27;)
ref=&#x27;&quot;&#x27;&quot;&#x27;TGTATATA&#x27;&quot;&#x27;&quot;&#x27;
print(&quot;| pos | ref | A | C | G | T |&quot;)
print(&quot;|---|---|---|---|---|---|&quot;)
for i in range(1,9):
    cells=[]
    for b in &#x27;&quot;&#x27;&quot;&#x27;ACGT&#x27;&quot;&#x27;&quot;&#x27;:
        s=p2[p2[f&#x27;&quot;&#x27;&quot;&#x27;site_p{i}&#x27;&quot;&#x27;&quot;&#x27;]==b][&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]
        cells.append(f&quot;{s.mean():.2f} ({len(s)})&quot; if len(s) else &quot;—&quot;)
    print(f&quot;| {i} | {ref[i-1]} | &quot;+&quot; | &quot;.join(cells)+&quot; |&quot;)
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
for c in [&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_25c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_37c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum1_dg&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutpum1_dg&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddg_pred&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;ddg_pred_6u&#x27;&quot;&#x27;&quot;&#x27;]:
    n=df[c].notna().sum(); print(c,n,f&quot;{n/len(df)*100:.1f}%&quot;)
PY&#x27;</pre><pre>| pos | ref | A | C | G | T |
|---|---|---|---|---|---|
| 1 | T | 3.74 (277) | 3.59 (37) | 3.41 (15) | 1.86 (1242) |
| 2 | G | 1.96 (441) | 3.71 (297) | 1.78 (791) | 3.53 (42) |
| 3 | T | 3.75 (260) | 3.96 (38) | 4.55 (3) | 1.88 (1270) |
| 4 | A | 1.87 (1217) | 3.69 (293) | 2.25 (27) | 3.22 (34) |
| 5 | T | 2.18 (115) | 2.68 (115) | 3.56 (44) | 2.17 (1297) |
| 6 | A | 2.05 (1301) | 3.28 (103) | 3.27 (60) | 3.09 (107) |
| 7 | T | 2.82 (98) | 3.34 (91) | 3.20 (47) | 2.09 (1335) |
| 8 | A | 2.07 (1295) | 3.39 (94) | 3.53 (48) | 2.67 (134) |
pum2_dg_25c 5206 100.0%
pum2_dg_37c 3605 69.2%
pum1_dg 4918 94.5%
mutpum1_dg 4792 92.0%
ddg_pred 5206 100.0%
ddg_pred_6u 4792 92.0%
</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-857e55ac82bc5de2&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/docs/data_overview.md&quot;: {
      &quot;type&quot;: &quot;add&quot;,
      &quot;content&quot;: &quot;# Данные PUM2 RNA-MaP: описание и перекодирование\n\n## 1. Источник\n\n| Поле | Значение |\n|---|---|\n| Файл | `data/1-s2.0-S1097276519302825-mmc4.xlsx` |\n| Статья | Jarmoskaite I. et al. *A Quantitative and Predictive Model for RNA Binding by Human Pumilio Proteins.* Molecular Cell 74(5):966–981.e18 (2019) |\n| DOI | `10.1016/j.molcel.2019.04.012` |\n| Метод | RNA-MaP (massively parallel RNA binding assay) |\n| Объект | PUM2 (основной), а также PUM1 и mutPUM1 |\n| Единицы энергии | `kcal/mol` |\n\nФайл — supplementary `mmc4`. Исходник не редактируется; все производные\nтаблицы собираются командой `python -m src.prepare_data`.\n\n## 2. Что находится в файле\n\nВ книге три листа:\n\n| Лист | Содержимое |\n|---|---|\n| `Legend` | Описание sublibraries и словарь модулей РНК-мотивов (cap/head/abdomen/feet/tail/kernel), а также scaffold-последовательностей. |\n| `Binding_data` | Главная таблица: **5 206 конструктов × 47 колонок** (44 заполненных + 3 пустых/сноска). Одна строка = один РНК-конструкт с измеренной энергией связывания. |\n| `Filters` | Сводка QC: сколько вариантов было задизайнено и сколько прошло каждый критерий отбора. На анализ Binding_data напрямую не влияет, но полезна для понимания фильтрации. |\n\n## 3. Структура Binding_data\n\n### 3.1 Идентификаторы и дизайн\n\n| Колонка (исходник) | Смысл |\n|---|---|\n| `Unnamed: 0` | Номер строки 0…5205; в перекодированной таблице — `construct_id`. |\n| `Library` | Sublibrary: `Ia`, `Ib`, `Ic`, `Id`, `Ie`, `If`. |\n| `Name` | Полное имя дизайна: `&lt;sublibrary&gt;_&lt;scaffold&gt;_&lt;модули&gt;_[мутации]`. |\n| `Scaffold` | Каркас: `S1a`, `S1b`, `S2a`, `S2b`. |\n| `Scaffold_5prime_Sequence` | Константный 5&#x27;-фланг scaffold. |\n| `Scaffold_3prime_Sequence` | Константный 3&#x27;-фланг scaffold. |\n\nВ `Name` для `Id` дополнительно закодирован подтип `Id_i`, `Id_ii`, `Id_iii`\n(в колонке `Library` все они схлопнуты в `Id`). Скрипт восстанавливает это в\nколонке `design_detail`.\n\n### 3.2 РНК и сайт связывания\n\n| Колонка (исходник) | Смысл |\n|---|---|\n| `Sequence` | Полная последовательность конструкта, включая стебель scaffold. ДНК-алфавит (`T`, не `U`). |\n| `Accessible_sequence*` | Последовательность, использованная в глобальном фите; для scaffold `S2a`/`S2b` исключён стебель. Именно её удобно использовать для моделирования. |\n| `PUF_KERNEL_SEQ` | Фактический связываемый регистр (kernel) длиной 8 нт для P2, 9 нт для P4, 10 нт для P5; вставки могут удлинять его до 15 нт. |\n| `PUF_CAP_SEQ` | Последовательность 5&#x27;-cap; пустая, если cap нет. |\n| `PUF_HEAD_SEQ`, `PUF_ABDOMEN_SEQ`, `PUF_FEET_SEQ` | Блоки kernel; их конкатенация всегда равна `PUF_KERNEL_SEQ`. |\n| `PUF_TAIL_SEQ` | Последовательность 3&#x27;-tail; пустая, если tail нет. |\n\n### 3.3 Модульная запись мотива\n\n`PUF_ENTIRE`, `PUF_KERNEL`, `PUF_CAP`, `PUF_HEAD`, `PUF_ABDOMEN`, `PUF_FEET`,\n`PUF_TAIL` — это **не варианты белка**, а коды модулей РНК-мотива:\n\n| Семейство | Референсный kernel (ДНК) | Длина |\n|---|---|---|\n| `P2` (консенсус PUM2) | `TGTATATA` | 8 |\n| `P4` (консенсус Puf4) | `TGTATATTA` | 9 |\n| `P5` (консенсус Puf5) | `TGTATTATTA` | 10 |\n\nМодули собираются по схеме `cap + (head + abdomen + feet) + tail`. Например,\nдля P2: `TGTA` (head) + `TA` (abdomen) + `TA` (feet) = `TGTATATA`.\nИменно `P2E.*` соответствует мотиву PUM2; `P4E.*` и `P5E.*` — мотивам других\nPumilio-белков, но связывание с PUM2 для них тоже измерено.\n\n### 3.4 Энергии связывания\n\n| Колонка | Смысл |\n|---|---|\n| `dG_fold_25C`, `dG_fold_37C` | Предсказанная энергия фолдинга РНК при 25/37 °C. |\n| `PUM2_dG_25C_mean`, `PUM2_dG_25C_error` | Среднее `ΔG` связывания PUM2 при 25 °C и его ошибка. |\n| `PUM2_ddG_25C` | `ΔΔG = ΔG + 13.45` — относительно референсного `ΔG = −13.45 kcal/mol`. |\n| `PUM2_number_clusters_25C_replicate1/2` | Число кластеров в двух репликах при 25 °C. |\n| `PUM2_dG_37C`, `PUM2_dG_37C_error`, `PUM2_ddG_37C`, `PUM2_number_clusters_37C` | То же для 37 °C. |\n| `PUM1_dG`, `PUM1_dG_error`, `PUM1_ddG`, `PUM1_number_clusters` | Измерения для PUM1. |\n| `mutPUM1_dG`, `mutPUM1_dG_error`, `mutPUM1_ddG`, `mutPUM1_number_clusters` | Измерения для мутанта PUM1. |\n| `ddG_pred`, `ddG_pred_6U` | Предсказания термодинамической модели статьи. `ddG_pred` — для PUM2 (25 °C); `ddG_pred_6U` — альтернативная версия, лучше всего согласующаяся с mutPUM1. |\n\n**Соглашение о знаке:** более отрицательное `ΔG` = более сильное связывание.\nПоложительная `ΔΔG` = ослабление связывания относительно консенсуса. Смещение\n`ΔG − ΔΔG` в исходной таблице постоянно и равно `−13.45`.\n\n### 3.5 QC и пропуски\n\n| Признак | Есть значений | Доля |\n|---|---:|---:|\n| `PUM2_dG_25C_mean` | 5 206 | 100 % |\n| `PUM2_dG_37C` | 3 605 | 69.2 % |\n| `PUM1_dG` | 4 918 | 94.5 % |\n| `mutPUM1_dG` | 4 792 | 92.0 % |\n| `ddG_pred` | 5 206 | 100 % |\n| `ddG_pred_6U` | 4 792 | 92.0 % |\n\nПропуски в 37 °C и mutPUM1 не случайны по дизайну: часть конструктов\nизмерялась только при 25 °C или только для PUM2. Поэтому при сравнении\nтемператур/белков нужно явно фильтровать строки или использовать\n`has_pum2_37c` / `has_pum1` / `has_mutpum1`.\n\n## 4. Sublibraries и scaffolds\n\n| Sublibrary | n | Что варьируется |\n|---|---:|---|\n| `Ia` | 83 | одиночные мутации консенсусных мотивов |\n| `Ib` | 890 | двойные мутации |\n| `Ic` | 1 567 | случайные остатки downstream от UGUA-ядра (PUM2: позиции 5–8) |\n| `Id_i` | 102 | варианты upstream-позиций −3…−1 |\n| `Id_ii` | 1 675 | варианты фланков −2, −1, +1, +2 и варианты UGUA-ядра |\n| `Id_iii` | 186 | варианты фланков −3, −2, −1, +1, +2 и варианты UGUA-ядра |\n| `Ie` | 693 | вставки 1–6 нт |\n| `If` | 10 | консенсусные последовательности и варианты ядра (UAUA, ACAC) |\n\n| Scaffold | n | 5&#x27;-фланг | 3&#x27;-фланг |\n|---|---:|---|---|\n| `S1a` | 3 207 | `TCTCTT` | `TCTCTT` |\n| `S1b` | 412 | `ACAAAC` | `ACAAAC` |\n| `S2a` | 976 | длинный стебель | длинный стебель |\n| `S2b` | 611 | длинный стебель | длинный стебель |\n\n`S2a`/`S2b` содержат стебель, который исключён из `Accessible_sequence*`; для\nмоделирования используйте `accessible_sequence`, а не `rna_sequence`.\n\n## 5. Распределения и корреляции\n\nОсновные числовые диапазоны (по всей таблице):\n\n| Величина | min | median | max |\n|---|---:|---:|---:|\n| `PUM2_dG_25C` | −13.898 | −10.714 | −8.831 |\n| `PUM2_ddG_25C` | −0.448 | 2.737 | 4.619 |\n| `PUM2_dG_37C` | −12.608 | −9.503 | −8.504 |\n| `PUM1_dG` | −13.017 | −9.560 | −6.698 |\n| `mutPUM1_dG` | −12.112 | −8.969 | −6.947 |\n| `ddG_pred` | −0.121 | 2.732 | 5.847 |\n\nКорреляции (Pearson, по строкам без пропусков):\n\n| Пара | r |\n|---|---:|\n| PUM2 25 °C ↔ PUM2 37 °C | 0.946 |\n| PUM2 25 °C ↔ PUM1 | 0.979 |\n| PUM2 25 °C ↔ mutPUM1 | 0.883 |\n| `ddG_pred` ↔ PUM2 25 °C | 0.966 |\n| `ddG_pred_6U` ↔ mutPUM1 | 0.921 |\n\nМодель статьи предсказывает `ΔΔG` PUM2 при 25 °C с RMSE ≈ 0.34 kcal/mol;\n98.9 % точек лежат в пределах 1 kcal/mol. Это хороший ориентир для собственной\nмодели.\n\nВ таблице 4 807 уникальных `accessible_sequence`; 399 строк дублируют\nпоследовательность (но не обязательно измерения). При train/test split и CV\nгруппируйте по последовательности/scaffold, иначе будет утечка.\n\n## 6. Перекодированная таблица\n\n`python -m src.prepare_data` создаёт в `data/processed/`:\n\n| Файл | Содержимое |\n|---|---|\n| `pum2_binding.csv` | 5 206 × 82: tidy-таблица, одна строка = конструкт. |\n| `pum2_p2_model.csv` | 1 571 × 64: model-ready матрица для 8-нт регистра P2. |\n| `library_summary.csv` | Число конструктов и доля непустых измерений по `design_detail`. |\n| `column_dictionary.csv` | Машиночитаемый словарь колонок (описание, dtype, число пропусков). |\n| `model_metadata.json` | Референсный kernel, target, список признаков и правила кодирования. |\n\n### 6.1 Основные группы колонок `pum2_binding.csv`\n\n- Идентификаторы: `construct_id`, `construct_name`, `design_detail`,\n  `sublibrary`, `scaffold`, `scaffold_5p`, `scaffold_3p`.\n- РНК/сайт: `rna_sequence`, `accessible_sequence`, `motif_family`,\n  `motif_reference_kernel`, `kernel_seq`, `cap_seq`, `head_seq`,\n  `abdomen_seq`, `feet_seq`, `tail_seq`, `motif_seq`, `kernel_length`,\n  `site_start_in_accessible`, `upstream_flank`, `downstream_flank`,\n  `flank_up3`…`flank_down2`, `site_p1`…`site_p15`.\n- Мутации: `n_puf_mutations`, `n_puf_insertions`, `mutation_tokens`,\n  `n_substitutions`, `n_insertions_decoded`, `n_unknown_tokens`,\n  `n_mismatches_vs_reference`.\n- Энергии: `dg_fold_25c`, `dg_fold_37c`, `pum2_dg_25c`,\n  `pum2_dg_25c_err`, `pum2_ddg_25c`, `pum2_n_clusters_25c_r1/r2`,\n  `pum2_dg_37c`, `pum2_dg_37c_err`, `pum2_ddg_37c`,\n  `pum2_n_clusters_37c`, `pum1_*`, `mutpum1_*`, `ddg_pred`, `ddg_pred_6u`.\n- Флаги: `has_pum2_25c`, `has_pum2_37c`, `has_pum1`, `has_mutpum1`,\n  `is_p2_register`.\n\nВажно: `n_puf_mutations` — счётчик из исходника, а не простое Hamming-расстояние\nдо консенсуса (он учитывает замены целых модулей и вставки). Для анализа\nмутаций используйте `n_substitutions`, `n_insertions_decoded` и\n`n_mismatches_vs_reference`.\n\n### 6.2 `pum2_p2_model.csv`\n\nПодмножество `is_p2_register == True`: семейство P2, kernel ровно 8 нт\n(1 571 строка). Это чистый регистр PUM2 для позиционной энергетической модели.\n\n- `core_p&lt;pos&gt;_&lt;base&gt;` — **effect coding** относительно консенсуса `TGTATATA`:\n  для каждой позиции оставлены индикаторы только для не-референсных оснований.\n  Референсное основание даёт все нули, поэтому интерсепт соответствует\n  консенсусу. Такая кодировка не коллинеарна с интерсептом.\n- `flank_up3_*`, `flank_up2_*`, `flank_up1_*`, `flank_down1_*`,\n  `flank_down2_*` — полный one-hot фланков −3…−1 и +1…+2.\n- Target: `pum2_ddg_25c`; вторичный — `pum2_ddg_37c`.\n- `ddg_pred`/`ddg_pred_6u` включены только для сравнения, **не как признаки**.\n\nПример аддитивной модели:\n\n```python\nimport pandas as pd\nfrom sklearn.linear_model import Ridge\n\ndf = pd.read_csv(\&quot;data/processed/pum2_p2_model.csv\&quot;)\ncore = [c for c in df.columns if c.startswith(\&quot;core_p\&quot;)]\nflank = [c for c in df.columns if c.startswith(\&quot;flank_\&quot;) and c.count(\&quot;_\&quot;) == 2]\nX = df[core + flank].to_numpy()\ny = df[\&quot;pum2_ddg_25c\&quot;].to_numpy()\nmodel = Ridge(alpha=1.0).fit(X, y)\n```\n\n## 7. Первый взгляд на мотив\n\nСредний `ΔΔG` (ккал/моль; в скобках — число конструктов) по основаниям в\nкаждой позиции 8-нт регистра P2. Референс — консенсус `TGTATATA`:\n\n| Позиция | Референс | A | C | G | T |\n|---|---|---|---|---|---|\n| 1 | T | 3.74 (277) | 3.59 (37) | 3.41 (15) | 1.86 (1242) |\n| 2 | G | 1.96 (441) | 3.71 (297) | 1.78 (791) | 3.53 (42) |\n| 3 | T | 3.75 (260) | 3.96 (38) | 4.55 (3) | 1.88 (1270) |\n| 4 | A | 1.87 (1217) | 3.69 (293) | 2.25 (27) | 3.22 (34) |\n| 5 | T | 2.18 (115) | 2.68 (115) | 3.56 (44) | 2.17 (1297) |\n| 6 | A | 2.05 (1301) | 3.28 (103) | 3.27 (60) | 3.09 (107) |\n| 7 | T | 2.82 (98) | 3.34 (91) | 3.20 (47) | 2.09 (1335) |\n| 8 | A | 2.07 (1295) | 3.39 (94) | 3.53 (48) | 2.67 (134) |\n\nУже видно каноническое ядро PUM2: сильные штрафы за замену `T` в позициях\n1, 3, 7; `A` в позициях 4, 6, 8; позиция 2 допускает `G` или `A`; позиция 5\nдопускает `T`/`A` и слабее — `C`. Это ожидаемо соответствует мотиву\n`UGUA[ACU]AUA` (в ДНК-записи — `TGTA[ACT]ATA`).\n\n## 8. Ограничения и следующие шаги\n\n- `pum2_ddg_25c` — относительная величина с референсом `−13.45`; не путайте с\n  абсолютным `ΔG`.\n- 37 °C-измерения неполные; сравнение температур требует парных фильтров.\n- Многие конструкты родственны друг другу; случайный split завысит качество.\n- `Ie`-вставки меняют длину kernel; для аддитивной 8-нт модели они исключены,\n  но их можно анализировать отдельно (indel-модель).\n- Следующие шаги: sequence logo, оценка позиционных коэффициентов с CI,\n  проверка coupling-эффектов, grouped CV и сравнение с `ddG_pred`.\n&quot;
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nA docs/data_overview.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -c &quot;import importlib.util as u; print(&#x27;&quot;&#x27;&quot;&#x27;sklearn&#x27;&quot;&#x27;&quot;&#x27;, bool(u.find_spec(&#x27;&quot;&#x27;&quot;&#x27;sklearn&#x27;&quot;&#x27;&quot;&#x27;)))&quot;&#x27;</pre><pre>sklearn True
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -c &quot;import sklearn; print(sklearn.__version__)&quot;&#x27;</pre><pre>1.6.1
</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-93adaf721d032ae5&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/requirements.txt&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -11 +11,2 @@\n Pygments==2.20.0\n+scikit-learn==1.6.1\n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM requirements.txt\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Ход работы</summary><p>Проверю model-ready матрицу smoke-тестом (Ridge) и целостность outputs.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd, numpy as np
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score, mean_squared_error

df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_p2_model.csv&#x27;&quot;&#x27;&quot;&#x27;)
core=[c for c in df.columns if c.startswith(&#x27;&quot;&#x27;&quot;&#x27;core_p&#x27;&quot;&#x27;&quot;&#x27;)]
flank=[c for c in df.columns if c.startswith(&#x27;&quot;&#x27;&quot;&#x27;flank_&#x27;&quot;&#x27;&quot;&#x27;) and c.count(&#x27;&quot;&#x27;&quot;&#x27;_&#x27;&quot;&#x27;&quot;&#x27;)==2]
X=df[core+flank].to_numpy(); y=df[&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;].to_numpy()
m=Ridge(alpha=1.0).fit(X,y); pred=m.predict(X)
print(&#x27;&quot;&#x27;&quot;&#x27;rows&#x27;&quot;&#x27;&quot;&#x27;,len(df),&#x27;&quot;&#x27;&quot;&#x27;features&#x27;&quot;&#x27;&quot;&#x27;,X.shape[1],&#x27;&quot;&#x27;&quot;&#x27;(core&#x27;&quot;&#x27;&quot;&#x27;,len(core),&#x27;&quot;&#x27;&quot;&#x27;flank&#x27;&quot;&#x27;&quot;&#x27;,len(flank),&#x27;&quot;&#x27;&quot;&#x27;)&#x27;&quot;&#x27;&quot;&#x27;)
print(&#x27;&quot;&#x27;&quot;&#x27;train R2&#x27;&quot;&#x27;&quot;&#x27;,round(r2_score(y,pred),4),&#x27;&quot;&#x27;&quot;&#x27;RMSE&#x27;&quot;&#x27;&quot;&#x27;,round(mean_squared_error(y,pred)**0.5,4))
print(&#x27;&quot;&#x27;&quot;&#x27;target missing&#x27;&quot;&#x27;&quot;&#x27;,df[&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;].isna().sum())
print(&#x27;&quot;&#x27;&quot;&#x27;feature dtypes ok&#x27;&quot;&#x27;&quot;&#x27;, all(np.issubdtype(df[c].dtype,np.number) for c in core+flank))
PY&#x27;</pre><pre>rows 1571 features 44 (core 24 flank 20 )
train R2 0.8617 RMSE 0.53
target missing 0
feature dtypes ok True
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;git status --short &amp;&amp; echo &#x27;&quot;&#x27;&quot;&#x27;---&#x27;&quot;&#x27;&quot;&#x27; &amp;&amp; cat .gitignore&#x27;</pre><pre> M README.md
 D data/atlantis.csv
 D notebooks/image-classifier.ipynb
 D notebooks/matplotlib.ipynb
 D notebooks/population.ipynb
 M requirements.txt
?? AGENTS.md
?? data/1-s2.0-S1097276519302825-mmc4.xlsx
?? data/processed/
?? docs/
?? src/
---
notebooks/data
notebooks/cifar_net.pth
.ipynb_checkpoints/
</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-97d79995cf198502&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/.gitignore&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -3 +3,5 @@\n .ipynb_checkpoints/\n+__pycache__/\n+*.pyc\n+.venv/\n+data/processed/\n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM .gitignore\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
d=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/column_dictionary.csv&#x27;&quot;&#x27;&quot;&#x27;)
print(&#x27;&quot;&#x27;&quot;&#x27;columns:&#x27;&quot;&#x27;&quot;&#x27;,len(d),&#x27;&quot;&#x27;&quot;&#x27;empty descriptions:&#x27;&quot;&#x27;&quot;&#x27;,(d.description.fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)==&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;).sum())
print(d[d.description.fillna(&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;)==&#x27;&quot;&#x27;&quot;&#x27;&#x27;&quot;&#x27;&quot;&#x27;].to_string())
print(&#x27;&quot;&#x27;&quot;&#x27;\nmodel metadata target check done&#x27;&quot;&#x27;&quot;&#x27;)
PY&#x27;</pre><pre>columns: 82 empty descriptions: 0
Empty DataFrame
Columns: [column, description, dtype, n_missing]
Index: []

model metadata target check done
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;apply_patch &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PATCH&#x27;&quot;&#x27;&quot;&#x27;
*** Begin Patch
*** Update File: src/prepare_data.py
@@
             n=(&quot;construct_id&quot;, &quot;size&quot;),
             n_p2_register=(&quot;is_p2_register&quot;, &quot;sum&quot;),
-            has_pum2_25c=(&quot;has_pum2_25c&quot;, &quot;mean&quot;),
-            has_pum2_37c=(&quot;has_pum2_37c&quot;, &quot;mean&quot;),
-            has_pum1=(&quot;has_pum1&quot;, &quot;mean&quot;),
-            has_mutpum1=(&quot;has_mutpum1&quot;, &quot;mean&quot;),
+            frac_pum2_25c=(&quot;has_pum2_25c&quot;, &quot;mean&quot;),
+            frac_pum2_37c=(&quot;has_pum2_37c&quot;, &quot;mean&quot;),
+            frac_pum1=(&quot;has_pum1&quot;, &quot;mean&quot;),
+            frac_mutpum1=(&quot;has_mutpum1&quot;, &quot;mean&quot;),
*** End Patch
PATCH
python -m src.prepare_data &gt;/tmp/prep.log &amp;&amp; tail -3 /tmp/prep.log &amp;&amp; python -c &quot;import pandas as pd; print(pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/library_summary.csv&#x27;&quot;&#x27;&quot;&#x27;).head(3).to_string())&quot;&#x27;</pre><pre>Success. Updated the following files:
M src/prepare_data.py
}
wrote /workspaces/codespaces-jupyter/data/processed/pum2_binding.csv (5206 x 82)
wrote /workspaces/codespaces-jupyter/data/processed/pum2_p2_model.csv (1571 x 64)
  design_detail     n  n_p2_register  frac_pum2_25c  frac_pum2_37c  frac_pum1  frac_mutpum1                                                            description
0            Ia    83             28            1.0       0.759036   0.951807      0.939759                                Single mutants of the consensus motifs.
1            Ib   890            284            1.0       0.513483   0.937079      0.883146                                Double mutants of the consensus motifs.
2            Ic  1567            260            1.0       0.706445   0.929164      0.908105  Randomized residues downstream of the UGUA core (PUM2 positions 5-8).
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;sed -n &#x27;&quot;&#x27;&quot;&#x27;1,200p&#x27;&quot;&#x27;&quot;&#x27; AGENTS.md&#x27;</pre><pre># AGENTS.md — проект PUM2 / RNA-MaP

## 1. О проекте

Эксплораторный анализ (EDA) и построение количественной модели энергии
связывания человеческого РНК-связывающего белка **PUM2** с РНК по данным
платформы RNA-MaP.

**Источник данных:** Jarmoskaite I. et al. *A Quantitative and Predictive Model
for RNA Binding by Human Pumilio Proteins.* Molecular Cell 74(5):966–981.e18
(2019). DOI: `10.1016/j.molcel.2019.04.012`. Файл
`data/1-s2.0-S1097276519302825-mmc4.xlsx` — supplementary `mmc4` к статье.

**Цель:** получить мотив (позиционно-аддитивную модель `ΔΔG(последовательность)`)
для PUM2, проверить его качество и устойчивость, а затем использовать для
предсказания сродства и occupанcy сайтов.

## 2. Структура репозитория

```
data/
  1-s2.0-...-mmc4.xlsx     # исходник, НЕ редактировать
  processed/               # генерируемые таблицы, НЕ редактировать вручную
src/
  prepare_data.py          # перекодирование исходной таблицы
docs/
  data_overview.md         # описание данных и словарь признаков
notebooks/                 # EDA и моделирование
AGENTS.md
README.md
requirements.txt
```

## 3. Контракт данных

- Исходный `.xlsx` — единственный источник истины; он read-only.
- Все производные таблицы создаются `python -m src.prepare_data` и
  воспроизводимы из исходника.
- Не удаляйте строки «на глаз». Пропуски и QC-флаги должны быть явными
  колонками, а не молчаливым `dropna()`.
- `construct_id` — исходный номер строки (0…5205); не переупорядочивайте его.

## 4. Научные соглашения (важно)

- Энергии — в `kcal/mol`.
- `ΔG &lt; 0` — сильное связывание; более отрицательное значение = сильнее.
- `ΔΔG` положительна для ослабления связывания. В таблице
  `pum2_ddg_* = pum2_dg_* + 13.45`, то есть отсчёт от референсного
  `ΔG_25C = −13.45 kcal/mol` (консенсус PUM2).
- Основной температурный режим — **25 °C** (`pum2_ddg_25c`); 37 °C — вторичный
  и имеет пропуски.
- Последовательности записаны в **ДНК-алфавите** (`T`, не `U`).
- Позиции сайта: отрицательные — upstream/cap, `1…L` — kernel (связываемый
  регистр), `&gt; L` — downstream/tail. Для PUM2-модели используйте
  `kernel_seq` длиной ровно 8 (`is_p2_register == True`).
- `rna_sequence` содержит полный конструкт, включая стебель scaffold;
  `accessible_sequence` — последовательность, реально использованная в
  глобальном фите (без стебля). Для моделирования используйте
  `accessible_sequence` / `kernel_seq`.
- `puf_entire` (`P2E.*`, `P4E.*`, `P5E.*`) — это **РНК-мотив**, а не вариант
  белка: P2E соответствует консенсусу PUM2, P4E/P5E — консенсусам Puf4/Puf5.
- `ddg_pred` — предсказание модели статьи для PUM2 (25 °C);
  `ddg_pred_6u` — альтернативное предсказание, лучше всего согласующееся с
  `mutpum1_ddg`. Не используйте их как признаки при обучении собственной
  модели на тех же данных — это утечка.

## 5. Правила моделирования и валидации

- Сначала EDA: распределения, пропуски, дубликаты, баланс sublibraries,
  выбросы, корреляции между репликами/температурами.
- Разделение train/test делать **с учётом scaffold и `accessible_sequence`**
  (grouped/stratified split), иначе родственные последовательности утекут
  между выборками.
- В таблице 399 дубликатов `accessible_sequence` — при split и CV
  группируйте по последовательности, а не по строке.
- Для аддитивной энергетической модели используйте effect-coding относительно
  консенсуса (`TGTATATA` для P2): на позицию оставляйте `k−1` индикатор,
  чтобы не было коллинеарности с intercept.
- Оценивайте модель по RMSE/MAE/R² на отложенной выборке и сравнивайте с
  простыми baseline (консенсус, только длина kernel, модель статьи).
- Учитывайте экспериментальную ошибку `pum2_dg_25c_err`; не переобучайтесь на
  шум.
- Фиксируйте seed (`0`) и версии пакетов.

## 6. Команды

```bash
pip install -r requirements.txt
python -m src.prepare_data            # пересобрать data/processed/
python -m src.prepare_data --check   # только валидация исходника
pytest -q                             # если/когда появятся тесты
```

## 7. Стиль кода

- Python 3.11+, `pandas`/`numpy`, type hints и короткие docstring.
- `snake_case` для колонок и функций, `PascalCase` для классов.
- Пути — через `pathlib.Path`, не хардкодьте абсолютные пути.
- Ноутбуки: один ноутбук = один вопрос; очищайте тяжёлые outputs перед
  коммитом, выводы EDA сохраняйте в `docs/` или `data/processed/`.
- Новые производные признаки добавляйте в `prepare_data.py`, а не вручную в
  ноутбуке, если они нужны нескольким анализам.

## 8. Чего нельзя делать

- Менять/перезаписывать исходный `.xlsx`.
- Молча отбрасывать строки, менять знак `ΔΔG` или единицы.
- Обучать модель на `ddg_pred`/`ddg_pred_6u` или на целевых `ΔΔG` как на
  признаках.
- Делать случайный split по строкам без группировки по последовательности.
- Коммитить большие бинарные артефакты и промежуточные модели без
  необходимости.

## 9. Definition of done для задачи

- Изменения воспроизводимы одной командой.
- Есть валидация инвариантов (kernel — подстрока, длины, пропуски, offset
  `ΔΔG`).
- Обновлены `docs/data_overview.md` и, при необходимости, `README.md`.
- Для модели указаны метрики на честном отложенном split и ограничения.
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;sed -n &#x27;&quot;&#x27;&quot;&#x27;1,120p&#x27;&quot;&#x27;&quot;&#x27; docs/data_overview.md&#x27;</pre><pre># Данные PUM2 RNA-MaP: описание и перекодирование

## 1. Источник

| Поле | Значение |
|---|---|
| Файл | `data/1-s2.0-S1097276519302825-mmc4.xlsx` |
| Статья | Jarmoskaite I. et al. *A Quantitative and Predictive Model for RNA Binding by Human Pumilio Proteins.* Molecular Cell 74(5):966–981.e18 (2019) |
| DOI | `10.1016/j.molcel.2019.04.012` |
| Метод | RNA-MaP (massively parallel RNA binding assay) |
| Объект | PUM2 (основной), а также PUM1 и mutPUM1 |
| Единицы энергии | `kcal/mol` |

Файл — supplementary `mmc4`. Исходник не редактируется; все производные
таблицы собираются командой `python -m src.prepare_data`.

## 2. Что находится в файле

В книге три листа:

| Лист | Содержимое |
|---|---|
| `Legend` | Описание sublibraries и словарь модулей РНК-мотивов (cap/head/abdomen/feet/tail/kernel), а также scaffold-последовательностей. |
| `Binding_data` | Главная таблица: **5 206 конструктов × 47 колонок** (44 заполненных + 3 пустых/сноска). Одна строка = один РНК-конструкт с измеренной энергией связывания. |
| `Filters` | Сводка QC: сколько вариантов было задизайнено и сколько прошло каждый критерий отбора. На анализ Binding_data напрямую не влияет, но полезна для понимания фильтрации. |

## 3. Структура Binding_data

### 3.1 Идентификаторы и дизайн

| Колонка (исходник) | Смысл |
|---|---|
| `Unnamed: 0` | Номер строки 0…5205; в перекодированной таблице — `construct_id`. |
| `Library` | Sublibrary: `Ia`, `Ib`, `Ic`, `Id`, `Ie`, `If`. |
| `Name` | Полное имя дизайна: `&lt;sublibrary&gt;_&lt;scaffold&gt;_&lt;модули&gt;_[мутации]`. |
| `Scaffold` | Каркас: `S1a`, `S1b`, `S2a`, `S2b`. |
| `Scaffold_5prime_Sequence` | Константный 5&#x27;-фланг scaffold. |
| `Scaffold_3prime_Sequence` | Константный 3&#x27;-фланг scaffold. |

В `Name` для `Id` дополнительно закодирован подтип `Id_i`, `Id_ii`, `Id_iii`
(в колонке `Library` все они схлопнуты в `Id`). Скрипт восстанавливает это в
колонке `design_detail`.

### 3.2 РНК и сайт связывания

| Колонка (исходник) | Смысл |
|---|---|
| `Sequence` | Полная последовательность конструкта, включая стебель scaffold. ДНК-алфавит (`T`, не `U`). |
| `Accessible_sequence*` | Последовательность, использованная в глобальном фите; для scaffold `S2a`/`S2b` исключён стебель. Именно её удобно использовать для моделирования. |
| `PUF_KERNEL_SEQ` | Фактический связываемый регистр (kernel) длиной 8 нт для P2, 9 нт для P4, 10 нт для P5; вставки могут удлинять его до 15 нт. |
| `PUF_CAP_SEQ` | Последовательность 5&#x27;-cap; пустая, если cap нет. |
| `PUF_HEAD_SEQ`, `PUF_ABDOMEN_SEQ`, `PUF_FEET_SEQ` | Блоки kernel; их конкатенация всегда равна `PUF_KERNEL_SEQ`. |
| `PUF_TAIL_SEQ` | Последовательность 3&#x27;-tail; пустая, если tail нет. |

### 3.3 Модульная запись мотива

`PUF_ENTIRE`, `PUF_KERNEL`, `PUF_CAP`, `PUF_HEAD`, `PUF_ABDOMEN`, `PUF_FEET`,
`PUF_TAIL` — это **не варианты белка**, а коды модулей РНК-мотива:

| Семейство | Референсный kernel (ДНК) | Длина |
|---|---|---|
| `P2` (консенсус PUM2) | `TGTATATA` | 8 |
| `P4` (консенсус Puf4) | `TGTATATTA` | 9 |
| `P5` (консенсус Puf5) | `TGTATTATTA` | 10 |

Модули собираются по схеме `cap + (head + abdomen + feet) + tail`. Например,
для P2: `TGTA` (head) + `TA` (abdomen) + `TA` (feet) = `TGTATATA`.
Именно `P2E.*` соответствует мотиву PUM2; `P4E.*` и `P5E.*` — мотивам других
Pumilio-белков, но связывание с PUM2 для них тоже измерено.

### 3.4 Энергии связывания

| Колонка | Смысл |
|---|---|
| `dG_fold_25C`, `dG_fold_37C` | Предсказанная энергия фолдинга РНК при 25/37 °C. |
| `PUM2_dG_25C_mean`, `PUM2_dG_25C_error` | Среднее `ΔG` связывания PUM2 при 25 °C и его ошибка. |
| `PUM2_ddG_25C` | `ΔΔG = ΔG + 13.45` — относительно референсного `ΔG = −13.45 kcal/mol`. |
| `PUM2_number_clusters_25C_replicate1/2` | Число кластеров в двух репликах при 25 °C. |
| `PUM2_dG_37C`, `PUM2_dG_37C_error`, `PUM2_ddG_37C`, `PUM2_number_clusters_37C` | То же для 37 °C. |
| `PUM1_dG`, `PUM1_dG_error`, `PUM1_ddG`, `PUM1_number_clusters` | Измерения для PUM1. |
| `mutPUM1_dG`, `mutPUM1_dG_error`, `mutPUM1_ddG`, `mutPUM1_number_clusters` | Измерения для мутанта PUM1. |
| `ddG_pred`, `ddG_pred_6U` | Предсказания термодинамической модели статьи. `ddG_pred` — для PUM2 (25 °C); `ddG_pred_6U` — альтернативная версия, лучше всего согласующаяся с mutPUM1. |

**Соглашение о знаке:** более отрицательное `ΔG` = более сильное связывание.
Положительная `ΔΔG` = ослабление связывания относительно консенсуса. Смещение
`ΔG − ΔΔG` в исходной таблице постоянно и равно `−13.45`.

### 3.5 QC и пропуски

| Признак | Есть значений | Доля |
|---|---:|---:|
| `PUM2_dG_25C_mean` | 5 206 | 100 % |
| `PUM2_dG_37C` | 3 605 | 69.2 % |
| `PUM1_dG` | 4 918 | 94.5 % |
| `mutPUM1_dG` | 4 792 | 92.0 % |
| `ddG_pred` | 5 206 | 100 % |
| `ddG_pred_6U` | 4 792 | 92.0 % |

Пропуски в 37 °C и mutPUM1 не случайны по дизайну: часть конструктов
измерялась только при 25 °C или только для PUM2. Поэтому при сравнении
температур/белков нужно явно фильтровать строки или использовать
`has_pum2_37c` / `has_pum1` / `has_mutpum1`.

## 4. Sublibraries и scaffolds

| Sublibrary | n | Что варьируется |
|---|---:|---|
| `Ia` | 83 | одиночные мутации консенсусных мотивов |
| `Ib` | 890 | двойные мутации |
| `Ic` | 1 567 | случайные остатки downstream от UGUA-ядра (PUM2: позиции 5–8) |
| `Id_i` | 102 | варианты upstream-позиций −3…−1 |
| `Id_ii` | 1 675 | варианты фланков −2, −1, +1, +2 и варианты UGUA-ядра |
| `Id_iii` | 186 | варианты фланков −3, −2, −1, +1, +2 и варианты UGUA-ядра |
| `Ie` | 693 | вставки 1–6 нт |
| `If` | 10 | консенсусные последовательности и варианты ядра (UAUA, ACAC) |

| Scaffold | n | 5&#x27;-фланг | 3&#x27;-фланг |
|---|---:|---|---|
| `S1a` | 3 207 | `TCTCTT` | `TCTCTT` |
| `S1b` | 412 | `ACAAAC` | `ACAAAC` |
</pre></details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-a8155d41b045d866&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/AGENTS.md&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -15,3 +15,3 @@\n для PUM2, проверить его качество и устойчивость, а затем использовать для\n-предсказания сродства и occupанcy сайтов.\n+предсказания сродства и занятости (occupancy) сайтов.\n \n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM AGENTS.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

<details><summary>Ход работы</summary><p>Финальная проверка: компиляция, наличие outputs и сводка изменений.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -m compileall -q src &amp;&amp; echo &quot;compile ok&quot;; ls -lh data/processed; git status --short&#x27;</pre><pre>compile ok
total 2.8M
-rw-rw-rw- 1 codespace codespace 6.0K Dec 10 18:07 column_dictionary.csv
-rw-rw-rw- 1 codespace codespace 1.1K Dec 10 18:07 library_summary.csv
-rw-rw-rw- 1 codespace codespace 1.4K Dec 10 18:07 model_metadata.json
-rw-rw-rw- 1 codespace codespace 2.5M Dec 10 18:07 pum2_binding.csv
-rw-rw-rw- 1 codespace codespace 365K Dec 10 18:07 pum2_p2_model.csv
 M .gitignore
 M README.md
 D data/atlantis.csv
 D notebooks/image-classifier.ipynb
 D notebooks/matplotlib.ipynb
 D notebooks/population.ipynb
 M requirements.txt
?? AGENTS.md
?? data/1-s2.0-S1097276519302825-mmc4.xlsx
?? docs/
?? src/
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python -m src.prepare_data --check 2&gt;&amp;1 | tail -20&#x27;</pre><pre>{
  &quot;n_rows&quot;: 5206,
  &quot;unique_construct_ids&quot;: true,
  &quot;kernel_in_accessible&quot;: true,
  &quot;motif_in_accessible&quot;: true,
  &quot;kernel_equals_head_abdomen_feet&quot;: true,
  &quot;ddg_offset_25c&quot;: {
    &quot;min&quot;: -13.450000000000001,
    &quot;max&quot;: -13.45
  },
  &quot;ddg_offset_constant&quot;: true,
  &quot;unknown_mutation_tokens&quot;: 0,
  &quot;n_p2_register&quot;: 1571
}
</pre></details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
r=df[df.n_insertions_decoded&gt;0].iloc[0]
print(r[[&#x27;&quot;&#x27;&quot;&#x27;construct_name&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;sublibrary&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;design_detail&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;motif_family&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;kernel_length&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;mutation_tokens&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;n_substitutions&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;n_insertions_decoded&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;flank_up1&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;flank_down1&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]].to_string())
print(&#x27;&quot;&#x27;&quot;&#x27;site_p1..p12:&#x27;&quot;&#x27;&quot;&#x27;, [r[f&#x27;&quot;&#x27;&quot;&#x27;site_p{i}&#x27;&quot;&#x27;&quot;&#x27;] for i in range(1,13)])
print(&#x27;&quot;&#x27;&quot;&#x27;\nmismatch summary by family:&#x27;&quot;&#x27;&quot;&#x27;)
print(df.groupby(&#x27;&quot;&#x27;&quot;&#x27;motif_family&#x27;&quot;&#x27;&quot;&#x27;)[&#x27;&quot;&#x27;&quot;&#x27;n_mismatches_vs_reference&#x27;&quot;&#x27;&quot;&#x27;].agg([&#x27;&quot;&#x27;&quot;&#x27;count&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;min&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;max&#x27;&quot;&#x27;&quot;&#x27;]).to_string())
PY&#x27;</pre><pre>construct_name          Ie_S1a_P4E.1_K4.1_C4.1_H4.1_[+4C]_A4.1_F4.1_T4.1
sublibrary                                                            Ie
design_detail                                                         Ie
motif_family                                                          P4
kernel_seq                                                    TGTACTATTA
kernel_length                                                         10
mutation_tokens                                                      +4C
n_substitutions                                                        0
n_insertions_decoded                                                   1
flank_up1                                                              T
flank_down1                                                            T
pum2_ddg_25c                                                       1.967
site_p1..p12: [&#x27;T&#x27;, &#x27;G&#x27;, &#x27;T&#x27;, &#x27;A&#x27;, &#x27;C&#x27;, &#x27;T&#x27;, &#x27;A&#x27;, &#x27;T&#x27;, &#x27;T&#x27;, &#x27;A&#x27;, nan, nan]

mismatch summary by family:
              count  min  max
motif_family                 
P2             1571  0.0  4.0
P4             1676  0.0  5.0
P5             1341  0.0  6.0
</pre></details>

### Codex

Готово. Проект размечен, данные перекодированы и проверены.

**Что сделано**
- `AGENTS.md:1` — описание проекта, структура, контракт данных, научные соглашения (`ΔG/ΔΔG`, ДНК-алфавит, позиции сайта), правила split/CV и чек-лист готовности.
- `docs/data_overview.md:1` — подробное описание таблицы: 3 листа, 5 206 конструктов, словарь колонок, sublibraries, scaffolds, пропуски, корреляции и первый взгляд на мотив.
- `src/prepare_data.py:1` — воспроизводимое перекодирование с валидацией инвариантов.
- `README.md:1` — проектное описание и быстрый старт.

**Что в исходной таблице**
- `Binding_data`: 5 206 РНК-конструктов × 47 колонок из RNA-MaP (Jarmoskaite et al., Mol Cell 2019).
- Измерения: PUM2 при 25 °C (все 5 206), PUM2 при 37 °C (3 605), PUM1 (4 918), mutPUM1 (4 792).
- `ΔΔG` отсчитывается от `ΔG = −13.45 kcal/mol`: `pum2_ddg = pum2_dg + 13.45`.
- `P2E.*` — РНК-мотив PUM2, референсный kernel `TGTATATA` (8 нт); `P4E/P5E` — мотивы Puf4/Puf5.
- Чистый PUM2-регистр (`is_p2_register`): 1 571 конструкт.

**Перекодированные файлы**
- `data/processed/pum2_binding.csv` — tidy-таблица 5 206 × 82: snake_case, декодированные мутации, позиции `site_p1…p15`, фланки, флаги пропусков.
- `data/processed/pum2_p2_model.csv` — model-ready матрица 1 571 × 64: 24 effect-coded признака ядра относительно `TGTATATA` + 20 one-hot фланков, target `pum2_ddg_25c`.
- `data/processed/library_summary.csv`, `column_dictionary.csv`, `model_metadata.json`.

**Проверки**
Валидация проходит: `kernel_seq` — подстрока `accessible_sequence`, `kernel = head+abdomen+feet`, offset `ΔΔG` постоянный, неизвестных токенов мутаций 0. Smoke-тест Ridge на P2-матрице: train R² ≈ 0.86, RMSE ≈ 0.53 ккал/моль.

Первый срез мотива уже виден: сильные штрафы за замены `T` в позициях 1, 3, 7 и `A` в 4, 6, 8; позиция 2 допускает `G/A`, позиция 5 — `T/A`, что соответствует `TGTA[ACT]ATA`.

Следующий логичный шаг — sequence logo, оценка позиционных коэффициентов с CI и честный grouped CV по последовательностям/scaffold. Могу собрать это в `notebooks/01_eda.ipynb`.

Примечание: уже отсутствовавшие файлы Codespaces (`data/atlantis.csv`, старые ноутбуки) я не трогал — они были удалены до начала работы.

## 2026-12-10 · 18:18:42 UTC

### Пользователь

Нарисуй картинку с распределением энергий связывания ddG_25, используй kdeplot

<details><summary>Ход работы</summary><p>Построю KDE распределения <code>pum2_ddg_25c</code> и сохраню рисунок в <code>docs/figures/</code>.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;mkdir -p docs/figures &amp;&amp; python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import matplotlib
matplotlib.use(&quot;Agg&quot;)
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv(&quot;data/processed/pum2_binding.csv&quot;)
x = df[&quot;pum2_ddg_25c&quot;].dropna()
mean, median = x.mean(), x.median()

sns.set_theme(style=&quot;whitegrid&quot;, context=&quot;talk&quot;)
fig, ax = plt.subplots(figsize=(9, 5.5))
sns.kdeplot(
    x=x,
    fill=True,
    color=&quot;#2a6f97&quot;,
    alpha=0.55,
    linewidth=2.2,
    bw_adjust=0.9,
    ax=ax,
)
ax.axvline(0, color=&quot;#c1121f&quot;, linestyle=&quot;--&quot;, linewidth=1.5, label=&quot;Consensus (ddG = 0)&quot;)
ax.axvline(mean, color=&quot;#014f86&quot;, linestyle=&quot;-&quot;, linewidth=1.5, label=f&quot;Mean = {mean:.2f}&quot;)
ax.axvline(median, color=&quot;#2c7da0&quot;, linestyle=&quot;:&quot;, linewidth=1.8, label=f&quot;Median = {median:.2f}&quot;)

ax.set_title(&quot;Distribution of PUM2 binding energies (ddG at 25 °C)&quot;, pad=14)
ax.set_xlabel(&quot;ddG_25 (kcal/mol)&quot;)
ax.set_ylabel(&quot;Density&quot;)
ax.legend(frameon=True, loc=&quot;upper right&quot;)
ax.margins(x=0.02)
fig.tight_layout()
fig.savefig(&quot;docs/figures/ddg_25_kde.png&quot;, dpi=200, bbox_inches=&quot;tight&quot;)
print(f&quot;n={len(x)}, mean={mean:.3f}, median={median:.3f}, min={x.min():.3f}, max={x.max():.3f}&quot;)
print(&quot;saved docs/figures/ddg_25_kde.png&quot;)
PY&#x27;</pre><pre>Matplotlib created a temporary cache directory at /tmp/matplotlib-9av4zj36 because the default path (/home/codespace/.config/matplotlib) is not a writable directory; it is highly recommended to set the MPLCONFIGDIR environment variable to a writable directory, in particular to speed up the import of Matplotlib and to better support multiprocessing.
n=5206, mean=2.638, median=2.737, min=-0.448, max=4.619
saved docs/figures/ddg_25_kde.png
</pre></details>

<details><summary>Просмотр изображения</summary><pre>{
  &quot;type&quot;: &quot;ImageView&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-b8d454178430ed5a&quot;,
  &quot;path&quot;: &quot;file:///workspaces/codespaces-jupyter/docs/figures/ddg_25_kde.png&quot;
}</pre></details>

<details><summary>Ход работы</summary><p>Добавлю рисунок в описание данных, чтобы артефакт был воспроизводимо привязан к EDA.</p>
</details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-bbe066affb291659&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/docs/data_overview.md&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -139,2 +139,6 @@\n \n+Распределение PUM2 `ΔΔG` при 25 °C (KDE, все 5 206 конструктов):\n+\n+![Распределение ddG_25](figures/ddg_25_kde.png)\n+\n Корреляции (Pearson, по строкам без пропусков):\n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM docs/data_overview.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

### Codex

Готово: KDE-распределение `pum2_ddg_25c` построено через `seaborn.kdeplot`.

- Рисунок: `docs/figures/ddg_25_kde.png`
- Вставлен в `docs/data_overview.md:1` (раздел про распределения)
- `n = 5 206`, mean `2.64`, median `2.74`, диапазон `−0.45 … 4.62 kcal/mol`
- На графике отмечены консенсус `ΔΔG = 0`, среднее и медиана
- Видно широкое, слегка бимодальное распределение: большая часть конструктов существенно слабее консенсуса, но есть хвост к `ΔΔG ≈ 0`.

## 2026-12-10 · 18:20:09 UTC

### Пользователь

нормально ли что значения больше нуля

<details><summary>Ход работы</summary><p>Проверю, какая доля значений положительна и как это соотносится с дизайном библиотеки.</p>
</details>

<details><summary>Команда и вывод · код выхода 0</summary><pre>/bin/bash -c &#x27;python - &lt;&lt;&#x27;&quot;&#x27;&quot;&#x27;PY&#x27;&quot;&#x27;&quot;&#x27;
import pandas as pd
df=pd.read_csv(&#x27;&quot;&#x27;&quot;&#x27;data/processed/pum2_binding.csv&#x27;&quot;&#x27;&quot;&#x27;)
x=df[&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]
print(&#x27;&quot;&#x27;&quot;&#x27;n&#x27;&quot;&#x27;&quot;&#x27;,len(x))
print(&#x27;&quot;&#x27;&quot;&#x27;&gt;0&#x27;&quot;&#x27;&quot;&#x27;, (x&gt;0).sum(), f&#x27;&quot;&#x27;&quot;&#x27;{(x&gt;0).mean()*100:.2f}%&#x27;&quot;&#x27;&quot;&#x27;)
print(&#x27;&quot;&#x27;&quot;&#x27;==0 approx&#x27;&quot;&#x27;&quot;&#x27;, ((x.abs()&lt;1e-9)).sum())
print(&#x27;&quot;&#x27;&quot;&#x27;&lt;=0&#x27;&quot;&#x27;&quot;&#x27;, (x&lt;=0).sum(), f&#x27;&quot;&#x27;&quot;&#x27;{(x&lt;=0).mean()*100:.2f}%&#x27;&quot;&#x27;&quot;&#x27;)
print(&#x27;&quot;&#x27;&quot;&#x27;&lt;0&#x27;&quot;&#x27;&quot;&#x27;, (x&lt;0).sum(), f&#x27;&quot;&#x27;&quot;&#x27;{(x&lt;0).mean()*100:.2f}%&#x27;&quot;&#x27;&quot;&#x27;)
print(&#x27;&quot;&#x27;&quot;&#x27;quantiles&#x27;&quot;&#x27;&quot;&#x27;, x.quantile([0,.01,.05,.25,.5,.75,.95,.99,1]).round(3).to_dict())
print(&#x27;&quot;&#x27;&quot;&#x27;\nIf (consensus/variants):&#x27;&quot;&#x27;&quot;&#x27;)
print(df[df.design_detail==&#x27;&quot;&#x27;&quot;&#x27;If&#x27;&quot;&#x27;&quot;&#x27;][[&#x27;&quot;&#x27;&quot;&#x27;construct_name&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;]].to_string(index=False))
print(&#x27;&quot;&#x27;&quot;&#x27;\nnegative ddG rows (&lt;=0):&#x27;&quot;&#x27;&quot;&#x27;)
print(df[df.pum2_ddg_25c&lt;=0][[&#x27;&quot;&#x27;&quot;&#x27;design_detail&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;kernel_seq&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;scaffold&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_ddg_25c&#x27;&quot;&#x27;&quot;&#x27;,&#x27;&quot;&#x27;&quot;&#x27;pum2_dg_25c_err&#x27;&quot;&#x27;&quot;&#x27;]].head(10).to_string(index=False))
PY&#x27;</pre><pre>n 5206
&gt;0 5055 97.10%
==0 approx 1
&lt;=0 151 2.90%
&lt;0 150 2.88%
quantiles {0.0: -0.448, 0.01: -0.136, 0.05: 0.185, 0.25: 1.781, 0.5: 2.737, 0.75: 3.703, 0.95: 4.457, 0.99: 4.58, 1.0: 4.619}

If (consensus/variants):
                            construct_name kernel_seq  pum2_ddg_25c
If_S1a_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_T3.1   TGTATATA        -0.010
If_S2b_P2E.1_K3.1_C3.1_H3.1_A3.1_F3.1_T3.1   TGTATATA         0.031
If_S1a_P2E.4_K3.3_C3.2_H3.3_A3.1_F3.1_T3.2   ACACTATA         3.489
If_S1a_P4E.2_K4.1_C4.2_H4.1_A4.1_F4.1_T4.2  TGTATATTA         0.451
If_S1a_P4E.3_K4.2_C4.2_H4.2_A4.1_F4.1_T4.2  TATATATTA         2.233
If_S2a_P2E.2_K3.1_C3.2_H3.1_A3.1_F3.1_T3.2   TGTATATA        -0.004
If_S2a_P2E.4_K3.3_C3.2_H3.3_A3.1_F3.1_T3.2   ACACTATA         2.985
If_S1b_P4E.3_K4.2_C4.2_H4.2_A4.1_F4.1_T4.2  TATATATTA         2.445
If_S2b_P2E.2_K3.1_C3.2_H3.1_A3.1_F3.1_T3.2   TGTATATA        -0.057
If_S1a_P5E.1_K5.1_C5.1_H5.1_A5.1_F5.1_T5.1 TGTATTATTA         1.658

negative ddG rows (&lt;=0):
design_detail kernel_seq scaffold  pum2_ddg_25c  pum2_dg_25c_err
           Ic   TGTAAATA      S1a        -0.176            0.207
           Ic  TGTATATAG      S1a        -0.274            0.248
           Ic  TGTATATAT      S1a        -0.106            0.204
           Ic  TGTAAATAA      S1a        -0.116            0.195
           If   TGTATATA      S1a        -0.010            0.202
           Ic  TGTAAATAG      S1a        -0.448            0.232
           Ic  TGTAAATAC      S1a        -0.107            0.207
           Ic  TGTAAATAT      S1a        -0.189            0.216
           Ic TGTATATAGT      S1a        -0.226            0.228
           Ic TGTAAATAAT      S1a        -0.002            0.201
</pre></details>

<details><summary>Ход работы</summary><p>Да, это нормально. Добавлю пояснение в описание данных, чтобы трактовка не путалась.</p>
</details>

<details><summary>Изменения файлов</summary><pre>{
  &quot;type&quot;: &quot;FileChange&quot;,
  &quot;id&quot;: &quot;chatcmpl-tool-be4ecaf859f51e01&quot;,
  &quot;changes&quot;: {
    &quot;/workspaces/codespaces-jupyter/docs/data_overview.md&quot;: {
      &quot;type&quot;: &quot;update&quot;,
      &quot;unified_diff&quot;: &quot;@@ -87,2 +87,11 @@\n \n+**Почему почти все `ΔΔG &gt; 0` (97.1 %):** библиотека построена как мутационный\n+скан консенсуса, а не как случайный пул РНК. Одиночные/двойные замены,\n+рандомизация и вставки вокруг оптимального мотива почти всегда ослабляют\n+связывание, поэтому распределение асимметрично с длинным правым хвостом.\n+Отрицательные `ΔΔG` (2.9 %, от −0.45 до 0) — это в основном шум измерений,\n+эффект окружения (фланки/scaffold) и редкие варианты, сравнимые с референсом.\n+`ΔΔG &gt; 0` не означает отсутствие связывания: абсолютный `ΔG` всё ещё\n+отрицателен, просто сродство слабее консенсусного.\n+\n ### 3.5 QC и пропуски\n&quot;,
      &quot;move_path&quot;: null
    }
  },
  &quot;status&quot;: &quot;completed&quot;,
  &quot;stdout&quot;: &quot;Success. Updated the following files:\nM docs/data_overview.md\n&quot;,
  &quot;stderr&quot;: &quot;&quot;
}</pre></details>

### Codex

Да, это ожидаемо и не ошибка.

- `ddG_25` — **относительная** величина: `ΔΔG = ΔG_варианта − ΔG_консенсуса`, где референс `ΔG = −13.45`. Поэтому `ΔΔG = 0` — консенсус, `> 0` — слабее него, `< 0` — сильнее.
- Библиотека — это мутационный скан консенсуса: замены, рандомизация, вставки. Почти любое отклонение от оптимального мотива ослабляет связывание, поэтому **97.1 % значений > 0** (mean ≈ 2.64, median ≈ 2.74).
- Абсолютное связывание при этом остаётся: даже при максимальном `ΔΔG = 4.62` получаем `ΔG ≈ −8.83 kcal/mol`, то есть белок всё ещё связывается, просто примерно в 2 400 раз слабее консенсуса. Для `ΔΔG ≈ 2.64` — примерно в 90 раз слабее.
- Отрицательные значения (2.9 %, от −0.45 до 0) — это шум измерений, эффект фланков/scaffold и редкие варианты, сопоставимые с референсом.

Если бы все значения были отрицательными, это, скорее всего, означало бы, что вы смотрите на абсолютный `ΔG`, а не на `ΔΔG`. Пояснение также добавлено в `docs/data_overview.md:1`.

## 2026-12-10 · 18:26:45 UTC

### Пользователь

что ты за модель

### Codex

Я — **Codex**, агент для работы с кодом в терминале, работаю на языковой модели OpenAI.

Точную версию/снапшот модели в этой сессии я не вижу — она не отображается в моём контексте. Если это важно, её можно посмотреть в настройках/документации Codex или в интерфейсе, где запущен агент.

По сути я здесь как coding-партнёр: читаю репозиторий, пишу и правлю код, запускаю проверки и помогаю с EDA/моделью для PUM2.
