/*
This file is part of Telegram Desktop,
the official desktop application for the Telegram messaging service.

For license and copyright information please follow this link:
https://github.com/telegramdesktop/tdesktop/blob/master/LEGAL
*/
#pragma once

// AyuGram: grouping modes for forwarding. Kept in a small header so ui/
// headers can use them without pulling in data_types.h -> data_peer_id.h.
namespace Data {

enum class GroupingOptions {
	GroupAsIs,
	RegroupAll,
	Separate,
};

} // namespace Data
