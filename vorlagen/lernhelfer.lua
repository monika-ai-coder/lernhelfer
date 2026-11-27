-- Pandoc-Filter für Lernhelfer-Blätter (Word-Ausgabe)
--
--   ::: {.linien anzahl=4}     -> 4 leere Schreiblinien
--   :::
--   ::: {.diktat woerter=37}   -> Text im Format "Diktat"
--   ::: {.abschreiben woerter=37}
--   ::: kasten                 -> Rahmen (Format "Kasten")
--   \newpage                   -> Seitenumbruch

local SEITENUMBRUCH = '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'

local function hat_klasse(el, name)
  for _, k in ipairs(el.classes) do
    if k == name then return true end
  end
  return false
end

function Div(el)
  if hat_klasse(el, "linien") then
    local anzahl = tonumber(el.attributes["anzahl"]) or 3
    local linien = {}
    for _ = 1, anzahl do
      table.insert(linien, pandoc.Para({ pandoc.Str("\u{00A0}") }))
    end
    return pandoc.Div(linien, pandoc.Attr("", {}, { ["custom-style"] = "Schreiblinie" }))
  end
  if hat_klasse(el, "diktat") or hat_klasse(el, "abschreiben") then
    el.attributes["custom-style"] = "Diktat"
    return el
  end
  if hat_klasse(el, "kasten") then
    el.attributes["custom-style"] = "Kasten"
    return el
  end
end

local function ist_umbruch(text)
  return text == "\\newpage" or text == "\\pagebreak"
end

function RawBlock(el)
  if (el.format == "tex" or el.format == "latex") and ist_umbruch(el.text) then
    return pandoc.RawBlock("openxml", SEITENUMBRUCH)
  end
end

function Para(el)
  if #el.content == 1 and el.content[1].t == "RawInline"
     and ist_umbruch(el.content[1].text) then
    return pandoc.RawBlock("openxml", SEITENUMBRUCH)
  end
end
