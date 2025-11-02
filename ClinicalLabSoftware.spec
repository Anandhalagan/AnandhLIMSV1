# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [('icons', 'icons'), ('fonts', 'fonts'), ('ui', 'ui'), ('reports', 'reports'), ('database.py', '.'), ('models.py', '.')]
binaries = [('C:\\Users\\Admin\\Desktop\\grok\\.venv\\Lib\\site-packages\\PyQt6\\Qt6\\bin\\Qt6Charts.dll', 'PyQt6\\Qt6\\bin'), ('C:\\Users\\Admin\\Desktop\\grok\\.venv\\Lib\\site-packages\\PyQt6\\Qt6\\bin\\Qt6ChartsQml.dll', 'PyQt6\\Qt6\\bin'), ('C:\\Users\\Admin\\Desktop\\grok\\.venv\\Lib\\site-packages\\PyQt6\\Qt6\\bin\\Qt6OpenGL.dll', 'PyQt6\\Qt6\\bin')]
hiddenimports = ['database', 'models', 'ui.main_window', 'ui.login_dialog', 'ui.components.patient_form', 'ui.components.test_table', 'ui.tabs.dashboard', 'ui.tabs.patient', 'ui.tabs.order', 'ui.tabs.test', 'ui.tabs.result', 'ui.tabs.user', 'ui.tabs.report', 'reports.pdf_generator', 'reports.invoice_generator', 'sqlalchemy', 'sqlalchemy.ext', 'sqlalchemy.ext.declarative', 'sqlalchemy.orm', 'sqlalchemy.engine', 'sqlalchemy.pool', 'sqlalchemy.event', 'sqlalchemy.util', 'sqlalchemy.sql', 'sqlalchemy.sql.expression', 'sqlalchemy.sql.functions', 'sqlalchemy.dialects', 'sqlalchemy.dialects.sqlite', 'sqlite3', 'cryptography', 'cryptography.fernet', 'cryptography.hazmat', 'cryptography.hazmat.primitives', 'cryptography.hazmat.primitives.kdf', 'cryptography.hazmat.primitives.kdf.pbkdf2', 'cryptography.hazmat.primitives.hashes', 'cryptography.hazmat.primitives.ciphers', 'cryptography.hazmat.primitives.serialization', 'cryptography.hazmat.primitives.asymmetric', 'cryptography.hazmat.primitives.asymmetric.rsa', 'cryptography.hazmat.primitives.asymmetric.ec', 'cryptography.hazmat.primitives.asymmetric.padding', 'cryptography.hazmat.primitives.padding', 'cryptography.hazmat.backends', 'cryptography.hazmat.backends.openssl', 'cryptography.hazmat.backends.openssl.backend', 'cryptography.x509', 'qrcode', 'PIL', 'PIL.Image', 'PIL.ImageDraw', 'PIL.ImageFont', 'reportlab', 'reportlab.lib', 'reportlab.lib.pagesizes', 'reportlab.platypus', 'reportlab.pdfgen', 'reportlab.pdfbase', 'reportlab.pdfbase.ttfonts', 'reportlab.lib.styles', 'reportlab.lib.colors', 'reportlab.lib.units', 'reportlab.platypus.doctemplate', 'reportlab.platypus.frames', 'reportlab.platypus.flowables', 'reportlab.platypus.tables', 'reportlab.platypus.paragraph', 'reportlab.platypus.paraparser', 'reportlab.graphics', 'reportlab.graphics.shapes', 'reportlab.graphics.charts', 'reportlab.graphics.widgets', 'reportlab.graphics.barcode']
tmp_ret = collect_all('PyQt6')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('PyQt6.QtCore')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('PyQt6.QtGui')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('PyQt6.QtWidgets')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('PyQt6.QtCharts')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='ClinicalLabSoftware',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=True,
    argv_emulation=False,
    target_arch='win32',
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='ClinicalLabSoftware',
)
