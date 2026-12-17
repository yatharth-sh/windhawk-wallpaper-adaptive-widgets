"""Windows regression tests. Run python tests/test_cutouts.py with Windhawk installed."""
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fast-wallpaper-switcher.wh.cpp").read_text(encoding="utf8")
CC = Path(os.environ["ProgramFiles"]) / "Windhawk/Compiler/bin/clang++.exe"


def section(start, end):
    first = SOURCE.index(start)
    return SOURCE[first:SOURCE.index(end, first)]


def png(width, height, alpha=True):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    row = b"\0" + b"\xff" * (width * 4 - 1) + bytes([0 if alpha else 255])
    return (b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(row * height)) + chunk(b"IEND", b""))


# Keep Windhawk settings in memory and control the display mode. File I/O,
# SHA-256, WIC decoding, ownership checks and scan logic are production code.
header = r'''
#include <windows.h>
#include <wincodec.h>
#include <shlwapi.h>
#include <wrl/client.h>
#include <algorithm>
#include <atomic>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <memory>
#include <mutex>
#include <string>
#include <unordered_map>
#include <vector>
using Microsoft::WRL::ComPtr;
std::atomic<bool> g_unloading{false};
std::unordered_map<std::wstring,std::wstring> settings;
std::wstring GetStoredString(PCWSTR key) { return settings[key]; }
bool UserSetString(PCWSTR key, PCWSTR value) { settings[key]=value; return true; }
bool VwIsVideoFile(const std::wstring&) { return false; }
int queries=0;
bool ScalesWallpaper() { ++queries; return true; }
'''
code = ''.join([
    section("constexpr PCWSTR kWallpaperTypes", "constexpr PCWSTR kVideoTypes"),
    section("std::wstring InkSubjectKey(", "bool ScalesWallpaper()"),
    section("struct SubjectLookup {", "std::vector<CutoutJob> g_cutoutJobs"),
    section("std::wstring GeneratedPath(", "bool FinishRefresh("),
    SOURCE[SOURCE.rindex("std::wstring ResolveSubject("):SOURCE.index("std::wstring InkSubjectFor(")],
    section("struct PictureStamp {", "void RefreshCutoutMonitor("),
])
main = r'''
int main() {
    assert(SUCCEEDED(CoInitializeEx(nullptr, COINIT_APARTMENTTHREADED)));
    const std::wstring output=L"out", file=L"pics\\a.png";
    const auto digest=SubjectFileHash(file);
    assert(digest.size()==64 && CanRefresh(file,output,digest));
    assert(MoveFileW(L"late.png",L"out\\a.png"));
    assert(!CanRefresh(file,output,digest));
    std::wstring missing;
    assert(ResolveSubject(file,output,missing)==L"out\\a.png" && missing.empty());
    assert(ResolveSubject(L"pics\\copy.png",output,missing)==L"out\\a.png");
    assert(ResolveSubject(L"other\\a.png",output,missing).empty() && !missing.empty());
    for (auto bad : {L"pics\\opaque.png",L"pics\\wrong.png"})
        assert(ResolveSubject(bad,output,missing).empty() && !missing.empty());
    settings[InkSubjectKey(file)]=kNoAutoSubject;
    assert(ResolveSubject(file,output,missing).empty() && missing.empty());
    settings.erase(InkSubjectKey(file));
    SubjectLookup fixed;
    fixed.queried=true;
    assert(!CompatibleSubjectSize(4,2,8,4,fixed));
    assert(CompatibleSubjectSize(8,4,8,4,fixed));
    CutoutScan coverage;
    coverage.folders={L"pics",output};
    coverage.output=output;
    coverage.countOnly=true;
    queries=0;
    assert(!ScanLocalPictures(&coverage));
    assert(coverage.all.total==4 && coverage.all.matched==2 && queries==1);
    CutoutScan scan;
    scan.output=output;
    scan.folders={L"many",L"extra"};
    scan.capacity=2;
    assert(!ScanLocalPictures(&scan) && scan.ready.empty());
    assert(scan.previous.size()==1001);
    assert(!ScanLocalPictures(&scan) && scan.ready.size()==2);
    assert(scan.ready[0].digest!=scan.ready[1].digest);
    scan.ready.clear();
    assert(!ScanLocalPictures(&scan) && scan.ready.empty());
    assert(DeleteFileW(L"extra\\extra.png"));
    assert(!ScanLocalPictures(&scan) && scan.previous.size()==1000);
    assert(MoveFileW(L"new.png",L"extra\\extra.png"));
    assert(!ScanLocalPictures(&scan) && scan.ready.empty());
    assert(!ScanLocalPictures(&scan) && scan.ready.size()==1);
    CoUninitialize();
    puts("PASS: matching, ownership, suppression, late arrivals, placement, coverage, stable scans, deduplication and removal");
}
'''

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        (work / "test.cpp").write_text(header + code + main, encoding="utf8")
        subprocess.run([CC, "-std=c++23", "-DUNICODE", "-D_UNICODE", "-static",
                        "test.cpp", "-o", "test.exe", "-lwindowscodecs", "-lole32",
                        "-lshlwapi", "-ladvapi32", "-luuid"], cwd=work, check=True)
        for name in ("pics", "other", "out", "many", "extra"):
            (work / name).mkdir()
        for name, w in [("pics/a", 8), ("pics/copy", 8), ("other/a", 10),
                        ("pics/opaque", 12), ("pics/wrong", 14), ("late", 4),
                        ("out/wrong", 5), ("extra/extra", 16), ("new", 18)]:
            (work / (name + ".png")).write_bytes(png(w, w // 2))
        (work / "out/opaque.png").write_bytes(png(12, 6, False))
        for i in range(1000):
            (work / f"many/{i}.png").write_bytes(png(6, 3))
        subprocess.run([work / "test.exe"], cwd=work, check=True, timeout=60)
