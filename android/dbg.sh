P=com.nexorallc.unzipo
adb install -r android/u.apk; adb logcat -c; adb logcat -G 8M
adb shell am start -n $P/.MainActivity; sleep 15
adb exec-out screencap -p > out/1.png
adb shell ps -A | grep -iE "unzipo|7zz" | tee out/ps.txt
adb logcat -d > out/log.txt; grep -iE "unzipo|chromium|translation|berberis|FATAL|SIGSYS|seccomp|tombstone|DEBUG  " out/log.txt | grep -vE "WindowManager|Transition|InputDisp" | tail -60 | cut -c1-240
L=$(adb shell pm path $P | tr -d '\r' | sed 's/package://;s/base.apk//'); adb shell ls -laR $L/lib
D=$(adb shell ls $L/lib | tr -d '\r'); echo "dir $D"
adb shell "cd /data/local/tmp; mkdir -p zd; (ZR_ENGINE=$L/lib/$D/lib7zz.so ZR_ANDROID=1 ZR_HOME=/sdcard ZR_DATA=/data/local/tmp/zd TMPDIR=/data/local/tmp timeout 12 $L/lib/$D/libunzipo.so; echo rc \$?) 2>&1 | head -60" | tee out/run.txt
adb shell "$L/lib/$D/lib7zz.so | head -3; echo rc \$?"
adb root; sleep 4; adb shell 'for p in $(pidof libunzipo.so); do echo "== $p"; cat /proc/$p/status | head -30; cat /proc/$p/wchan; ls -la /proc/$p/fd; done; cat /data/tombstones/tombstone_00 | head -60' | tee out/proc.txt
