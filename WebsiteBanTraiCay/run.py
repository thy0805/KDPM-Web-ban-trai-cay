import os
import subprocess
import time
import webbrowser

base_dir = os.path.dirname(os.path.abspath(__file__))
possible_paths = [
    os.path.join(base_dir, 'WebsiteBanTraiCay', 'WebOrganicFood', 'WebOrganicFood'),
    os.path.join(base_dir, 'WebOrganicFood', 'WebOrganicFood'),
    os.path.join(base_dir, '..', 'WebsiteBanTraiCay', 'WebOrganicFood', 'WebOrganicFood'),
]

web_path = None
for path in possible_paths:
    if os.path.exists(os.path.join(path, 'Web.config')):
        web_path = path
        break

if not web_path:
    for root, dirs, files in os.walk(base_dir):
        if 'Web.config' in files and 'WebOrganicFood.csproj' in files:
            web_path = root
            break

if web_path:
    sln_path = os.path.join(os.path.dirname(web_path), 'WebOrganicFood.sln')
    msbuild_paths = [
        r"C:\Program Files\Microsoft Visual Studio\18\Community\MSBuild\Current\Bin\MSBuild.exe",
        r"C:\Program Files\Microsoft Visual Studio\2022\Community\MSBuild\Current\Bin\MSBuild.exe",
        r"C:\Program Files (x86)\Microsoft Visual Studio\2019\Community\MSBuild\Current\Bin\MSBuild.exe",
    ]
    
    msbuild_path = None
    for path in msbuild_paths:
        if os.path.exists(path):
            msbuild_path = path
            break
            
    if msbuild_path and os.path.exists(sln_path):
        subprocess.run([msbuild_path, sln_path, "/t:Build", "/p:Configuration=Debug"])

    iis_express_64 = r"C:\Program Files\IIS Express\iisexpress.exe"
    iis_express_32 = r"C:\Program Files (x86)\IIS Express\iisexpress.exe"
    iis_path = iis_express_64 if os.path.exists(iis_express_64) else iis_express_32
    
    if os.path.exists(iis_path):
        cmd = [iis_path, f"/path:{web_path}", "/port:44321"]
        subprocess.Popen(cmd)
        time.sleep(2)
        webbrowser.open("http://localhost:44321")
