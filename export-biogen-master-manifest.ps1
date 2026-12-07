$ErrorActionPreference='Stop'
$assembly=Get-Content Biogen_Master_Assembly.json -Raw|ConvertFrom-Json
if(!$assembly.saved){throw 'The assembly has not saved'}
$inner=Get-Content BiogenMasterSource/sources.json -Raw|ConvertFrom-Json -AsHashtable
$industrial=Get-Content BiogenMasterSource/industrial-sources.json -Raw|ConvertFrom-Json -AsHashtable
$cdn=@{rail=36883;ring=36887;catwalk=34185;tank=17360;pod=21143;flasks=37167}
$names=@{locker='LOCK 3 Office Locker Bank';shower='Shower Cabin';exam='Clinical Examination Table';prep='Commercial Prep Table';dining='COMMON 280 Communal Work Table';cabinet='Display Cabinet with Objects';medcart='Three Shelf Medical Supply Cart';bed='Bunk Bed with Bedding';scope='Stereo Microscope';rail='Handrail Run';ring='Reactor Cavity Ring';catwalk='Service Catwalk Section';tank='Specimen Tank, Empty';pod='Specimen Containment Tank';flasks='Flask Set'}
$rows=foreach($p in ($assembly.sources.PSObject.Properties|Sort-Object Name)){
    $key=$p.Name
    $source='';$download='';$license='CC0 1.0';$commercial='Yes'
    if($inner.ContainsKey($key)){
        $slug=$inner[$key]; $source="https://www.innerscene.com/tools/library/3d-parts/$slug"; $download="https://www.innerscene.com/api/library/$slug/download"
    }elseif($industrial.ContainsKey($key)){
        $source="https://3dassets.dev/assets/$($industrial[$key])";$download="https://cdn.3dassets.dev/assets/$($cdn[$key])/v1/model.glb"
    }elseif($p.Value -like '/Game/Art/PolyHaven/*'){
        $source="https://polyhaven.com/a/$key";$download=$source
    }elseif($p.Value -like '/Game/StarterContent/*'){
        $source='https://dev.epicgames.com/documentation/en-us/unreal-engine/starter-content-in-unreal-engine?application_version=5.1'
        $license='Epic Unreal Engine Starter Content'
        $commercial='Subject to Epic terms'
        $download='Existing project content'
    }else{
        $source='Biogen_Room02_Asset_Sources.md'
        $download='Previously imported and documented'
    }
    [pscustomobject]@{Asset=($names[$key] ?? $key);Source=$source;Download=$download;License=$license;CommercialUse=$commercial;UnrealAsset=$p.Value}
}
$rows | Export-Csv -Encoding utf8 -NoTypeInformation Biogen_Master_Asset_Manifest.csv
