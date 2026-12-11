import sys, numpy as np, cv2
args = sys.argv[1:]
sys.argv = ['r', 'none']
import importlib.util; spec = importlib.util.spec_from_file_location('r', 'render.py'); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
a, b, out = float(args[0]), float(args[1]), args[2]
fr = []
for n in range(int(a * 10), int(b * 10)):
    im = np.array(R.frame(n / 10).convert('L'))
    fr.append(cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA))
np.save(out, np.array(fr))
