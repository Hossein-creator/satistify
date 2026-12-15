from PIL import Image;import glob,sys
d=sys.argv[1];fs=sorted(glob.glob(d+'/f_*.png'),key=lambda f:float(f.split('f_')[-1][:-4]));W=270;H=480
im=Image.new('RGB',(W*5,H*((len(fs)+4)//5)))
for i,f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((W,H)),((i%5)*W,(i//5)*H))
im.save(sys.argv[2],quality=85)
