-- Pandoc-Filter für Lernhelfer-Blätter (Word-Ausgabe)
--
--   ::: {.linien anzahl=4}     -> 4 leere Schreiblinien
--   :::
--   ::: {.diktat woerter=37}   -> Text im Format "Diktat"
--   ::: {.abschreiben woerter=37}
--   ::: kasten                 -> Rahmen (Format "Kasten")
--   \newpage                   -> Seitenumbruch

-- leerer, winziger Absatz mit "Seitenumbruch davor": erzeugt keine Leerseite,
-- wenn die vorige Seite schon voll ist
local SEITENUMBRUCH = '<w:p><w:pPr><w:pageBreakBefore/>'
  .. '<w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/>'
  .. '<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>'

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

-- Tabellen über die ganze Breite; Spaltenbreite nach dem längsten Inhalt
-- (mindestens 15 Zeichen, damit leere Schreibspalten Platz haben)
function Table(el)
  local laengen = {}
  local function zeile_messen(row)
    for i, cell in ipairs(row.cells) do
      local n = utf8.len(pandoc.utils.stringify(cell.contents)) or 0
      laengen[i] = math.max(laengen[i] or 15, n)
    end
  end
  for _, row in ipairs(el.head.rows) do zeile_messen(row) end
  for _, body in ipairs(el.bodies) do
    for _, row in ipairs(body.body) do zeile_messen(row) end
  end
  local summe = 0
  for i = 1, #el.colspecs do summe = summe + (laengen[i] or 15) end
  for i, spec in ipairs(el.colspecs) do
    el.colspecs[i] = { spec[1], (laengen[i] or 15) / summe }
  end
  return el
end
