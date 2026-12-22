pkgname=darkly-frost
pkgver=1.0.0
pkgrel=1
pkgdesc='Darkly Frost, Frost Air and a shared opaque Plasma style with flat frame edges'
arch=(any)
url='https://github.com/umeshwayakole27/darkly-frost'
license=('GPL-2.0-only')
depends=(libplasma)
makedepends=(git python)
_commit=ffd6955019c9f2efe62acb63ec15c9da4e5402a9
source=("darkly-upstream::git+https://github.com/Bali10050/Darkly.git#commit=$_commit"
        'generate.py' 'verify.py')
sha256sums=('SKIP' '89e0dfbc5236534bff3cad52cc35de831c63e41c4ace7b2cf60daeebc43881a9' '2da17e6f0a285c8f5fbefc301b4932fb96d3eb3c3436aa470b1d51aaef680c2b')

prepare() {
    [[ $(git -C "$srcdir/darkly-upstream" rev-parse HEAD) == "$_commit" ]] || return 1
}

build() {
    cd "$srcdir"
    rm -rf -- "$srcdir/styles"
    python generate.py darkly-upstream styles "$pkgver"
}

check() {
    cd "$srcdir"
    python verify.py darkly-upstream styles
}

package() {
    install -dm755 "$pkgdir/usr/share/plasma/desktoptheme"
    cp -r "$srcdir"/styles/* "$pkgdir/usr/share/plasma/desktoptheme/"
}
