_G.verbose_debug = true -- Universal "on-off" spot for if we want spammy logging messages
--- Print an output ONLY if debugging is on (both 'QuickMessage' aka in-game and 'print' so log file)
function _G.DebugPrint(string)
    if _G.verbose_debug ~= true then
        return
    end
    QuickMessage(string, "ARCHIPELAGO_ICON")
    print("DEBUG -- " .. string)
end

-- BIT-MASK HELPER FUNCTIONS -------------------------------------------------------------------------------------------
local max_bitmask_value = 256 -- Local area to reference, in case it's changed in C at a later date.

---Basic validation that the variable fits within the mask range we can fit into our MetaVault value.
---@param value number
---@return boolean
local function IsValid15BitMask(value)
    if type(value) ~= "number" then
        return false -- In case it's not a number (why did someone do this?)
    end
    if math.floor(value) ~= value then
        return false -- In case it's a float and not an int (which is what we expect)
    end
    if value < 0 or value > 32767 then
        return false -- A general 'bounds' check that we are in legal '15-bit' range.
    end
    return true
end

---Performs the function inside `callback` for each input in `entries`
---@param bit_value number Variable to check against
---@param entries table<any> Table of up to *15* entries, any more are dropped (less is fine)
---@param callback fun(key: any, result: boolean)
function _G.ForEachBitInMask(bit_value, entries, callback)
    assert(IsValid15BitMask(bit_value) == true, "bit_value didn't appear to be a valid bitmask")
    assert(type(entries) == "table", "Entries was not given a valid table")
    assert(#entries > 0, "Entries MUST have at least one argument")
    assert(type(callback) == "function", "Must provide function to handle each result")
    local mask = 1
    for index = 1, math.min(#entries, 15) do
        callback(entries[index], math.floor(bit_value / mask) % 2 == 1)
        mask = mask * 2
    end
end

---Iterate through each thing in `entries` and after finishing write the result to MetaValue `meta_index`
---@param meta_index number which meta-index to save to
---@param entries table<any> Table of up to *15* entries, any more are dropped (less is fine)
---@param callback fun(key: any, result: boolean)
function _G.CalculateAndWriteMetaBitmask(meta_index, entries, callback)
    assert(type(meta_index) == "number", "meta_index must be a number")
    assert(meta_index > 0 and meta_index <= max_bitmask_value and math.floor(meta_index) == meta_index, "meta_index must be a whole-number within 1 - " .. max_bitmask_value)
    assert(type(entries) == "table", "Entries was not given a valid table")
    assert(#entries > 0, "Entries MUST have at least one argument")
    assert(type(callback) == "function", "Must provide function to handle each result")
    local mask_value = 0
    for index = 1, math.min(#entries, 15) do
        local result = callback(entries[index])
        assert(type(result) == "boolean", "Callback MUST return true/false")
        mask_value = _G.WriteAndGetBitmaskValue(mask_value, index, result)
    end
    if GetMetaValue(meta_index) == mask_value then
        return -- Not modifying. Don't need to do anything.
    end
    SetMetaValue(meta_index, mask_value)
end

---Writes and returns the calculated 15-Bitmask of `input`, after changing `index` to `value`
---@param input number starting value to modify
---@param index number Position in it to write to
---@param value boolean Value to assign to the mask
function _G.WriteAndGetBitmaskValue(input, index, value)
    assert(type(input) == "number", "input must be a number")
    assert(IsValid15BitMask(input), "input is NOT a valid bitmask")
    assert(type(index) == "number", "index must be a number")
    assert(index > 0 and index <= 15 and math.floor(index) == index, "index must be a whole-number within 1 - 15")
    assert(type(value) == "boolean", "value must be true or false")
    local mask = 2 ^ (index - 1)
    local mask_value = (math.floor(input / mask) % 2) == 1
    if mask_value == value then
        return input -- Not modifying. Don't need to do anything.
    end
    if value then
        input = input + mask
    else
        input = input - mask
    end
    return input
end
-- END OF BIT-MASK HELPER FUNCTIONS ------------------------------------------------------------------------------------

APSettings = require("ap_settings")
VaultIndex = require("meta_vault_table")
TempleRecipes = require("temple_recipe_table")
ItemLocationTables = require("item_location_tables")
BoxLocations = require("box_locations")
SentLocations = require("sent_locations")
CommandsMain = require("commands_main")
ReceivedLocations = require("received_locations")

--will get called when the game starts
function OnGameStart()
    CommandsMain.MainSetup()
    IncreaseStartingGold()
    FunOptions(APSettings)
    if APSettings.ShuffleTilesets then
        Map.default_texture = APSettings.SwappedTileset
    end
end

--will get called when the game is loaded from the Save/Load menu
function OnGameLoad()
    CommandsMain.MainSetup()
    if APSettings.ShuffleTilesets then
        Map.default_texture = Game.swapped_texture --not sure why, it randomly shifts the tileset up by 1 otherwise.
    end
end