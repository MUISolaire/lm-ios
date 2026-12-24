import sys
b = open(sys.argv[1] + "/misc/fonts/Roboto-Medium.ttf", "rb").read()
open(sys.argv[2], "w").write("static const unsigned char roboto_font[] = {" + ",".join(map(str, b)) + "};\nstatic const unsigned roboto_font_len = sizeof roboto_font;\n")
