import base64, struct, zlib
def save_png(path, w, h, rgba, level=9):
    raw = bytearray()
    stride = w*4
    for y in range(h):
        raw.append(0)
        raw += rgba[y*stride:(y+1)*stride]
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t+d) & 0xffffffff)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(bytes(raw), level))
    png += chunk(b'IEND', b'')
    open(path,'wb').write(png)

def crop(rgba, w, x, y, cw, ch):
    out = bytearray()
    for j in range(ch):
        i = ((y+j)*w + x)*4
        out += rgba[i:i+cw*4]
    return bytes(out)

def scale(rgba, w, h, k):
    out = bytearray(w*k*h*k*4)
    for y in range(h):
        row = bytearray(w*k*4)
        for x in range(w):
            px = rgba[(y*w+x)*4:(y*w+x)*4+4]
            for i in range(k):
                row[(x*k+i)*4:(x*k+i)*4+4] = px
        for i in range(k):
            o = (y*k+i)*w*k*4
            out[o:o+w*k*4] = row
    return bytes(out)

def compose_frames(frames, fw, fh, ncols=None, pad=0, bg=(0,0,0,0)):
    n = len(frames)
    ncols = ncols or n
    nrows = (n + ncols - 1)//ncols
    W = ncols*(fw+pad); H = nrows*(fh+pad)
    out = bytearray(bytes(bg)*(W*H))
    for k, f in enumerate(frames):
        cx = (k % ncols)*(fw+pad); cy = (k//ncols)*(fh+pad)
        for y in range(fh):
            o = ((cy+y)*W + cx)*4
            out[o:o+fw*4] = f[y*fw*4:(y+1)*fw*4]
    return W, H, bytes(out)
