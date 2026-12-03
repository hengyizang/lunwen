function hash=gfrp_curation_sha256(filename)
%GFRP_CURATION_SHA256 SHA-256 of the exact binary workbook using MATLAB's JVM.
    if ~isfile(filename), error('GFRP:SHA:Missing','Missing file: %s',filename); end
    if ~usejava('jvm')
        error('GFRP:SHA:JVM','Java VM is needed to verify the immutable workbook SHA-256.');
    end
    stream=fopen(filename,'rb');
    if stream<0, error('GFRP:SHA:Read','Cannot read %s',filename); end
    closer=onCleanup(@()fclose(stream)); %#ok<NASGU>
    md=java.security.MessageDigest.getInstance('SHA-256');
    while ~feof(stream)
        block=fread(stream,1048576,'*uint8');
        if ~isempty(block), md.update(typecast(block,'int8')); end
    end
    hash=lower(reshape(dec2hex(typecast(md.digest(),'uint8'),2)',1,[]));
end
