norm<-function(s)gsub('[^a-z0-9]','',tolower(s))
findcol<-function(d,options,required=TRUE){ k<-match(norm(options),norm(names(d)));k<-k[!is.na(k)];
 if(length(k))names(d)[k[1]] else if(required)stop('Cannot find ',paste(options,collapse='/'),' among ',paste(names(d),collapse=', ')) else NA_character_ }
