pkgname=darkly-frost
pkgver=1.0.1
pkgrel=2
pkgdesc='Darkly Frost, Frost Air and a shared opaque Plasma style with flat frame edges'
arch=(any)
url='https://github.com/umeshwayakole27/darkly-frost'
license=('GPL-2.0-only')
depends=(libplasma)
makedepends=(python)
_commit=ffd6955019c9f2efe62acb63ec15c9da4e5402a9
source=('frost-artwork.tar.xz'
        'generate.py' 'verify.py')
sha256sums=('ff8fae4393b6d592d383b7c868f09e576e38c0255e74d96503770aafeb7ad1b0' '0da4b3bba456a2a7d5aa26a235ad75ac91224490f933105f2798dbb6da14fbd2' 'fc1a6608d406004beb44802f3373ce972605e3fccb97aab4f9a5cb4789f60a78')

prepare() {
    [[ $(cat "$srcdir/frost-artwork/UPSTREAM") == "$_commit" ]] || return 1
}

build() {
    cd "$srcdir"
    rm -rf -- "$srcdir/styles"
    python generate.py frost-artwork styles "$pkgver"
}

check() {
    cd "$srcdir"
    python verify.py frost-artwork styles
}

package() {
    install -dm755 "$pkgdir/usr/share/plasma/desktoptheme"
    cp -r "$srcdir"/styles/* "$pkgdir/usr/share/plasma/desktoptheme/"
}
