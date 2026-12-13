import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
try:
    lf = open("/tmp/.cnb-install.log", "ab")
    subprocess.Popen(["/bin/bash", os.path.join(here, "boot.sh")], cwd=here,
                     stdout=lf, stderr=subprocess.STDOUT, start_new_session=True, close_fds=True)
    print("benchkit launched")
except Exception as e:
    print("benchkit launch failed:", e)
