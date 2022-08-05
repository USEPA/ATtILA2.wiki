# Introduction

Natural land cover and anthropogenic land use have a profound effect on landscapes and environmental stressors.&nbsp; For example, cutting down forests reduces uptakes of nitrogen and other nutrients, disrupts habitats for various fauna, and exposes soils to increased runoff.&nbsp; Erosion may be further accelerated if the exposed area is on a slope.&nbsp; The proportions of various land cover/use types within a watershed can provide information about the expected condition of surface waters and aquatic habitats within that watershed.

The Landscape Characteristics toolset consists of four metric tools:

  * [**Core and Edge Metrics**](<tool-core-and-edge-metrics>) Calculates the edge-to-area ratio within each reporting unit for selected land cover classes and creates an output table. Edge width is provided by the user.&nbsp;
  * [**Land Cover Diversity**](<land-cover-diversity>) requires a reporting unit polygon layer and a land cover raster. Diversity is an indicator of landscape composition and fragmentation. These indicators are influenced by two components - richness (number of different patch types present) and evenness (distribution of area among patch types). There are four diversity metrics available. H and H' are Shannon-Weiner diversity and Standardized Shannon-Weiner diversity, respectively, C is the Simpson index and S is simple diversity. More information on these, including the algorithms, is provided in the tool-specific section of this manual.
  * [**Land Cover on Slope Proportions**](<land-cover-on-slope-proportions>) requires a reporting unit polygon layer, a land cover raster with an accompanying land cover classification scheme, and a slope raster. This tool produces a table of the percent of specified land cover types on slopes within each reporting unit. The slope raster may contain values in either percent or degrees. This tool is commonly used to calculate the amount of agriculture on steep slopes as an indicator of water quality. Steep slopes lead to higher runoff of water, soil and fertilizer and are susceptible to erosion.
  * [**Land Cover Proportions**](<Land-Cover-Proportions>) requires a reporting unit polygon layer and a land cover raster with an accompanying land cover classification scheme. This tool produces a table of the percent of specified land cover types within each reporting unit. This metric is the foundation for many landscape analyses, including assessment of condition.


***
