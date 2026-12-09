/*
This is the source code of AyuGram for Desktop.
//
// We do not and cannot prevent the use of our code,
// but be respectful and credit the original author.
//
// Copyright @Radolyn, 2026
*/
#include "ayu/utils/text_replaces.h"
#include "ayu/ayu_settings.h"
#include <QString>
#include <QRegularExpression>

namespace AyuUtils {

QString applyTextReplaces(const QString &text) {
    const auto &settings = AyuSettings::getInstance();
    const auto &replaces = settings.textReplaces();
    
    if (replaces.empty()) {
        return text;
    }
    
    QString result = text;
    for (const auto &[from, to] : replaces) {
        result.replace(from, to);
    }
    
    return result;
}

} // namespace AyuUtils