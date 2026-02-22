# ██████╗   ███████╗ ██╗    ██╗ ███████╗            ██████╗    ██████╗             ██████╗   ██████╗    ██████╗   ███████╗
# ██╔══██╗ ██╔════╝ ██║    ██║ ██╔════╝            ██╔══██╗ ██╔═══██╗          ██╔════╝ ██╔═══██╗ ██╔══██╗ ██╔════╝
# ██║    ██║ █████╗     ██║    ██║ ███████╗            ██║    ██║ ██║      ██║         ██║          ██║      ██║ ██║    ██║ █████╗  
# ██║    ██║ ██╔══╝    ╚██╗  ██╔╝ ╚════██║           ██║    ██║ ██║      ██║         ██║          ██║      ██║ ██║    ██║ ██╔══╝  
# ██████╔╝ ███████╗  ╚████╔╝  ███████║            ██████╔╝╚██████╔╝          ╚██████╗ ╚██████╔╝  ██████╔╝ ███████╗
# ╚═════╝  ╚══════╝    ╚═══╝     ╚══════╝            ╚═════╝    ╚═════╝             ╚═════╝   ╚═════╝    ╚═════╝   ╚══════╝

#  Made With 💓 By - Sree ( Devs Do Code )
#  YouTube Channel: https://www.youtube.com/@devsdocode

"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

      - Support: https://buymeacoffee.com/devsdocode
      - Patreon: https://patreon.com/DevsDoCode

"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

#  For any questions or concerns, reach out to us via our social media handles.
#  Our top choice for contact is Telegram: https://t.me/devsdocode
#  You can also find us on other platforms listed above. We're here to help!

#  - YouTube Channel: https://www.youtube.com/@DevsDoCode
#  - Telegram Group: https://t.me/devsdocode
#  - Discord Server: https://discord.gg/ehwfVtsAts
#  - Instagram:
#    - Personal: https://www.instagram.com/sree.shades_/
#    - Channel: https://www.instagram.com/devsdocode_/

"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

    - Support: https://buymeacoffee.com/devsdocode
    - Patreon: https://patreon.com/DevsDoCode

"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
#  ------------------------------------------------------------------------------
#  Dive into the world of coding with Devs Do Code - where passion meets programming!
#  Make sure to hit that Subscribe button to stay tuned for exciting content!

#  Pro Tip: For optimal performance and a seamless experience, we recommend using
#  the default library versions demonstrated in this demo. Your coding journey just
#  got even better! Happy coding!
#  ----------------------------------------------------------------------------

import subprocess
import webbrowser
import ctypes
from ctypes import wintypes
import pygetwindow as gw

from IMPORTS import *

def _restore_notepad_window() -> bool:
    # Prefer title-based window restore for packaged Notepad (WindowsApps path).
    try:
        wins = gw.getWindowsWithTitle("Notepad")
        if wins:
            w = wins[0]
            try:
                if getattr(w, "isMinimized", False):
                    w.restore()
                w.activate()
            except Exception:
                # Some backends require restore even if not minimized.
                try:
                    w.restore()
                except Exception:
                    pass
                try:
                    w.activate()
                except Exception:
                    pass
            return True
    except Exception:
        pass
    return False

def _minimize_notepad_window() -> bool:
    try:
        wins = gw.getWindowsWithTitle("Notepad")
        if wins:
            w = wins[0]
            try:
                w.minimize()
            except Exception:
                return False
            return True
    except Exception:
        pass
    return False

def _restore_process_window(exe_name: str) -> bool:
    """
    Best-effort: restore and foreground the first visible top-level window
    owned by any process matching exe_name (e.g. 'notepad.exe').
    """
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    EnumWindows = user32.EnumWindows
    EnumWindows.restype = wintypes.BOOL
    EnumWindows.argtypes = [wintypes.WNDPROC, wintypes.LPARAM]

    IsWindowVisible = user32.IsWindowVisible
    IsWindowVisible.restype = wintypes.BOOL
    IsWindowVisible.argtypes = [wintypes.HWND]

    GetWindowThreadProcessId = user32.GetWindowThreadProcessId
    GetWindowThreadProcessId.restype = wintypes.DWORD
    GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]

    OpenProcess = kernel32.OpenProcess
    OpenProcess.restype = wintypes.HANDLE
    OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]

    QueryFullProcessImageNameW = kernel32.QueryFullProcessImageNameW
    QueryFullProcessImageNameW.restype = wintypes.BOOL
    QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]

    CloseHandle = kernel32.CloseHandle
    CloseHandle.restype = wintypes.BOOL
    CloseHandle.argtypes = [wintypes.HANDLE]

    ShowWindow = user32.ShowWindow
    ShowWindow.restype = wintypes.BOOL
    ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]

    SetForegroundWindow = user32.SetForegroundWindow
    SetForegroundWindow.restype = wintypes.BOOL
    SetForegroundWindow.argtypes = [wintypes.HWND]

    GetForegroundWindow = user32.GetForegroundWindow
    GetForegroundWindow.restype = wintypes.HWND
    GetForegroundWindow.argtypes = []

    GetWindowThreadProcessId_fg = user32.GetWindowThreadProcessId

    GetCurrentThreadId = kernel32.GetCurrentThreadId
    GetCurrentThreadId.restype = wintypes.DWORD
    GetCurrentThreadId.argtypes = []

    AttachThreadInput = user32.AttachThreadInput
    AttachThreadInput.restype = wintypes.BOOL
    AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]

    SW_RESTORE = 9
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

    target = exe_name.lower()
    found_hwnd = {"hwnd": None}

    def _pid_matches(pid: int) -> bool:
        hproc = OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not hproc:
            return False
        try:
            buf_len = wintypes.DWORD(1024)
            buf = ctypes.create_unicode_buffer(buf_len.value)
            ok = QueryFullProcessImageNameW(hproc, 0, buf, ctypes.byref(buf_len))
            if not ok:
                return False
            path = buf.value.lower()
            return path.endswith("\\" + target) or path.endswith("/" + target) or path.endswith(target)
        finally:
            CloseHandle(hproc)

    @wintypes.WNDPROC
    def _enum_proc(hwnd, lparam):
        if not IsWindowVisible(hwnd):
            return True
        pid = wintypes.DWORD(0)
        GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value and _pid_matches(pid.value):
            found_hwnd["hwnd"] = hwnd
            return False
        return True

    EnumWindows(_enum_proc, 0)
    hwnd = found_hwnd["hwnd"]
    if not hwnd:
        return False

    # Restore even if minimized, then try to foreground.
    ShowWindow(hwnd, SW_RESTORE)

    fg = GetForegroundWindow()
    fg_pid = wintypes.DWORD(0)
    fg_tid = GetWindowThreadProcessId_fg(fg, ctypes.byref(fg_pid)) if fg else 0
    cur_tid = GetCurrentThreadId()
    win_tid = GetWindowThreadProcessId_fg(hwnd, ctypes.byref(wintypes.DWORD(0)))

    attached = False
    try:
        if fg_tid and win_tid and fg_tid != win_tid:
            AttachThreadInput(fg_tid, win_tid, True)
            attached = True
        SetForegroundWindow(hwnd)
    finally:
        if attached:
            AttachThreadInput(fg_tid, win_tid, False)

    return True

while True:

    speech = listener.listen()

    if speech.lower().startswith("jarvis") or speech.lower().endswith("jarvis"):
        speech = speech[6:].strip()
        print("Updated Speech:", speech)

        # Deterministic local actions (avoid relying on LLM classification for OS tasks).
        speech_lower = speech.lower().strip()
        if "notepad" in speech_lower and any(k in speech_lower for k in ("minimize", "minimise", "hide")):
            try:
                if _minimize_notepad_window():
                    speak("Minimizing Notepad.")
                else:
                    speak("I couldn't find an open Notepad window to minimize.")
            except Exception as e:
                speak(f"Failed to minimize Notepad. {e}")
            continue

        if "notepad" in speech_lower and any(
            k in speech_lower for k in ("open", "launch", "start", "restore", "bring", "show")
        ):
            try:
                if _restore_notepad_window() or _restore_process_window("notepad.exe"):
                    speak("Restoring Notepad.")
                else:
                    speak("Opening Notepad.")
                    subprocess.Popen(["notepad.exe"])
            except Exception as e:
                speak(f"Failed to open Notepad. {e}")
            continue

        if "youtube" in speech_lower and any(k in speech_lower for k in ("open", "launch", "start")):
            speak("Opening YouTube.")
            try:
                webbrowser.open("https://www.youtube.com/")
            except Exception as e:
                speak(f"Failed to open YouTube. {e}")
            continue

        response_img_or_text = concurrent.futures.ThreadPoolExecutor().submit(
            Groq_TEXT.generate,
            "Text to Classify -->" + speech,
            system_prompt=BISECTORS.image_requests_v3,
            verbose=False,
        )
        response_classifier = concurrent.futures.ThreadPoolExecutor().submit(
            Groq_TEXT.generate,
            "Text to Classify -->" + speech,
            system_prompt=BISECTORS.complex_task_classifier_v5,
            verbose=False,
        )
        default_response = concurrent.futures.ThreadPoolExecutor().submit(
            Groq_TEXT.generate,
            history_manager.history,
            system_prompt=INSTRUCTIONS.human_response_v3_AVA,
            verbose=False,
        )
        
        concurrent.futures.wait([response_img_or_text, response_classifier, default_response])
        print("Response Classifier >> ", "\033[91m" + response_classifier.result() + "\033[0m")
        print("Image or Text Classifier >> ", "\033[91m" + response_img_or_text.result() + "\033[0m")

        if "yes" in response_img_or_text.result().lower():
            speak("Sure Sir, Generating Your Image")
            decohere_ai.generate(speech)
            continue
        
        elif all(x in response_classifier.result().lower() for x in ("vision", "website", "call", "youtube")):
            print("\033[91mConfused with Classification. Using Default Response\033[0m")
            if (default_response.result() or "").strip():
                speak(default_response.result())

        elif "system control" in response_classifier.result().lower():
            # Create a ThreadPoolExecutor and submit the speak function
            with concurrent.futures.ThreadPoolExecutor() as executor:
                speak_future = executor.submit(speak, "Sure Sir. Setting the Required Settings")

                speech_lower = speech.lower()
                if "dark" in speech_lower or "light" in speech_lower:
                    theme = 0 if "dark" in speech_lower else 1
                    system_theme.WindowsThemeManager().set_theme(theme)
                elif any(alignment in speech_lower for alignment in ["left", "center", "centre", "right"]):
                    alignment = 0 if "left" in speech_lower else 1
                    taskbar.TaskbarCustomizer().set_alignment(alignment)
                elif "temperature" in speech_lower:
                    taskbar.TaskbarCustomizer().set_temperature_display(1)

                speak_future.result()

        elif "vision" in response_classifier.result().lower():
            concurrent.futures.ThreadPoolExecutor().submit(speak("Analysing, Please Wait"))
            image_path = camera_vision.realtime_vision()
            response_vison = deepInfra_VISION.generate(speech, system_prompt=INSTRUCTIONS.vison_realtime_v1, image_path=image_path)
            print("AI>>", response_vison)
            os.remove(image_path)
            speak(response_vison)

        elif "call" in response_classifier.result().lower():
            speak("Sure Sir. Calling")
            # make_call.call()

        elif "website" in response_classifier.result().lower():
            site_markdown = jenna_reader.fetch_website_content(chrome_latest_url.get_latest_chrome_url())
            response = openrouter.generate(f"METEDATA: {site_markdown}\n\nQUERY: {speech}", system_prompt="Keep you responses very short and concise")
            speak(response, voice="Salli")

        else: 
            # taskExecutor.process_query(speech)
            print("AI>>", default_response.result())
            if (default_response.result() or "").strip():
                speak(default_response.result())

    else:
        history_manager.store_history(history_manager.history + [{"role": "user", "content": speech}])
        print("\033[93mHuman >> {}\033[0m".format(speech))

        # chat_response = Phind.generate(history_manager.history, system_prompt=INSTRUCTIONS.hindi_only_system_prompt_v3, stream=True)
        # chat_response = Phind.generate(history_manager.history, system_prompt=INSTRUCTIONS.human_response_v3_AVA, stream=True)
        
        # chat_response = Pi_Ai.generate(speech, prints=False)
        chat_response = Groq_TEXT.generate(speech)
        print("\n\033[92mJARVIS >> {}\033[0m\n".format(chat_response))
        history_manager.update_file(speech, chat_response)
        if (chat_response or "").strip():
            speak(chat_response)
        
        # engine.speak(chat_response, voice="hi-IN-Wavenet-D")














    # ai_response = Phind.generate(speech, stream=False)
    # ai_response = openrouter.generate(speech, stream=False)
    # ai_response = hf_api.generate(speech, stream=False)
    # ai_response = liaobots.generate(speech)
    # ai_response = groq_web_access.generate(speech)
    # ai_response = openrouter.generate(speech)
    # ai_response = deepInfra_TEXT.generate(speech)
    # sources, ai_response = Blackbox_ai.generate(speech, system_prompt="Keep your Responses very short and concise", web_access=True, stream=False)
        
    # print("AI >>", ai_response.replace("@web_search", ""))
    # speak(ai_response)

    # if 'call' in speech:
    #     speak("Sure Sir. Calling")
    #     make_call.call()

    # speak("Sure sir, generating images for you")
    # images_link = deepInfra_IMG.generate(speech)
    # print(images_link)
