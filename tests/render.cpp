// Render each straight slice in isolation. Test the outermost pixels as well as the center.
#include <QImage>
#include <QPainter>
#include <QStringList>
#include <QSvgRenderer>
#include <iostream>

int main(int argc, char **argv)
{
    if (argc < 2) return 2;
    for (int i = 1; i < argc; ++i) {
        QSvgRenderer svg(QString::fromLocal8Bit(argv[i]));
        if (!svg.isValid()) return 2;
        QRgb center = 0;
        for (const QString &part : QStringList{"center", "top", "bottom", "left", "right"}) {
            if (!svg.elementExists(part)) return 2;
            QImage image(64, 64, QImage::Format_ARGB32_Premultiplied);
            image.fill(Qt::transparent);
            QPainter painter(&image);
            svg.render(&painter, part, QRectF(0, 0, 64, 64));
            painter.end();
            if (part == "center") center = image.pixel(32, 32);
            const bool vertical = part == "top" || part == "bottom";
            for (int x = 0; x < 64; ++x) {
                if (!qAlpha(center) || (vertical ? image.pixel(32, x) : image.pixel(x, 32)) != center) {
                    std::cerr << argv[i] << " " << part.toStdString() << " pixel " << x << '\n';
                    return 1;
                }
            }
        }
    }
    return 0;
}
