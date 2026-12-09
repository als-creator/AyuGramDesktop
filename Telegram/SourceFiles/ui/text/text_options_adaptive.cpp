/*
This is the source code of AyuGram for Desktop.
//
// We do not and cannot prevent the use of our code,
// but be respectful and credit the original author.
//
// Copyright @Radolyn, 2026
*/
#include "ui/text/text_options_adaptive.h"
#include "ayu/ayu_settings.h"

namespace Ui {

int AdaptiveMsgMaxWidth() {
    const auto &settings = AyuSettings::getInstance();
    if (settings.adaptiveBubbles()) {
        // In adaptive mode, use a much larger width
        return st::columnMaximalWidthLeft * 2;
    }
    return st::msgMaxWidth;
}

} // namespace Ui