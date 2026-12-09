/*
This is the source code of AyuGram for Desktop.
//
// We do not and cannot prevent the use of our code,
// but be respectful and credit the original author.
//
// Copyright @Radolyn, 2026
*/
#include "ayu/utils/font_utils.h"
#include "ayu/ayu_settings.h"
#include "styles/style_widgets.h"

namespace AyuUtils {

const style::font &MessageFont() {
    const auto &settings = AyuSettings::getInstance();
    if (!settings.customFont().isEmpty()) {
        // Return a custom font (this would need font loading implementation)
        // For now, we'll just return the default font
        return st::msgFont;
    }
    return st::msgFont;
}

} // namespace AyuUtils